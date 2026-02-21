import socket
import threading
import json
import pickle # Útil para enviar objetos Python complexos via bytes
from blockchain import Blockchain
class Node:
    def __init__(self, host, port, id_node):
        self.host = host
        self.port = port
        self.id_node = id_node
        self.blockchain = Blockchain()
        self.mempool = []
        self.vizinhos = [] # Lista de tuplas (host, port)

        # Inicia o servidor em uma thread separada
        self.server_thread = threading.Thread(target=self.iniciar_servidor)
        self.server_thread.start()
        print(f"Nó {id_node} rodando em {host}:{port}")

    def iniciar_servidor(self):
        """Cria o socket para ouvir outros nós."""
        servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        servidor.bind((self.host, self.port))
        servidor.listen(5)

        while True:
            conexao, endereco = servidor.accept()
            # Trata cada nova mensagem em uma thread para não bloquear
            threading.Thread(target=self.lidar_com_mensagem, args=(conexao,)).start()

    def lidar_com_mensagem(self, conexao):
        """Processa os dados recebidos (pode ser uma nova transação ou um novo bloco)."""
        try:
            dados = conexao.recv(4096)
            mensagem = pickle.loads(dados) # Desempacota o objeto

            tipo = mensagem.get("tipo")
            conteudo = mensagem.get("conteudo")

            if tipo == "NOVA_TRANSACAO":
                self.mempool.append(conteudo)
                print(f"\n[Nó {self.id_node}] Nova transação recebida via rede.")
            
            elif tipo == "NOVO_BLOCO":
                # Aqui entraria a lógica de consenso (verificar se o bloco é válido)
                print(f"\n[Nó {self.id_node}] Novo bloco recebido! Validando...")
                self.blockchain.cadeia.append(conteudo)

        except Exception as e:
            print(f"Erro ao processar mensagem: {e}")
        finally:
            conexao.close()

    def enviar_para_vizinhos(self, tipo, conteudo):
        """Envia dados para todos os nós conhecidos."""
        mensagem = {"tipo": tipo, "conteudo": conteudo}
        dados = pickle.dumps(mensagem)

        for v_host, v_port in self.vizinhos:
            try:
                cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                cliente.connect((v_host, v_port))
                cliente.send(dados)
                cliente.close()
            except ConnectionRefusedError:
                print(f"Vizinho {v_host}:{v_port} está offline.")

    def minerar_e_propagar(self):
        """Minera o bloco e avisa a rede toda."""
        if self.minerar_bloco_pendente():
            ultimo = self.blockchain.ultimo_bloco()
            print(f"Propagando bloco {ultimo.index} para a rede...")
            self.enviar_para_vizinhos("NOVO_BLOCO", ultimo)