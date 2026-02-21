from bloco import Bloco
class Blockchain:
    def __init__(self):
        self.cadeia = []
        self.dificuldade = 2  # Começamos baixo para ser rápido
        self.criar_bloco_genesis()

    def criar_bloco_genesis(self):
        """Cria o primeiro bloco da rede (bloco 0)."""
        genesis = Bloco(0, "0", "Bloco Gênesis", self.dificuldade)
        self.cadeia.append(genesis)

    def ultimo_bloco(self):
        return self.cadeia[-1]

    def adicionar_bloco(self, transacoes):
        """Cria, minera e adiciona um novo bloco à corrente."""
        novo_bloco = Bloco(
            len(self.cadeia), 
            self.ultimo_bloco().hash, 
            transacoes, 
            self.dificuldade
        )
        self.cadeia.append(novo_bloco)
        print(f"Bloco #{novo_bloco.index} adicionado com sucesso!")

    def e_valida(self):
        """Verifica se a integridade da blockchain foi mantida."""
        for i in range(1, len(self.cadeia)):
            atual = self.cadeia[i]
            anterior = self.cadeia[i-1]

            # 1. O hash do bloco atual ainda é válido?
            if atual.hash != atual.calcular_hash():
                print(f"Erro: O hash do Bloco {i} foi alterado!")
                return False

            # 2. O bloco atual aponta corretamente para o hash do anterior?
            if atual.antiga_hash != anterior.hash:
                print(f"Erro: A corrente foi quebrada no Bloco {i}!")
                return False
                
        return True