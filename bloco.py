import time
import hashlib

class Bloco:
    def __init__(self, index, antiga_hash, transacoes, nonce=0):
        self.index = index
        self.antiga_hash = antiga_hash
        self.transacoes = transacoes
        self.nonce = nonce
        self.hash = self.calculate_hash()
        self.timestamp = time.time()
        self.dificuldade = '000'
    def calculate_hash(self):
        conteudo = (
            str(self.index) + 
            str(self.antiga_hash) + 
            str(self.transacoes) + 
            str(self.timestamp) + 
            str(self.nonce)
        )
        return hashlib.sha256(conteudo.encode('utf-8')).hexdigest()
    def minerar_bloco(self):
        """O 'Proof of Work': incrementa o nonce até achar um hash que comece com N zeros."""
        alvo = "0" * self.dificuldade  # Ex: "0000" se dificuldade for 4
        
        while True:
            hash_tentativa = self.calcular_hash()
            
            # Se o hash começar com os zeros necessários, o bloco está minerado
            if hash_tentativa.startswith(alvo):
                print(f"Bloco {self.index} minerado! Nonce: {self.nonce} | Hash: {hash_tentativa}")
                return hash_tentativa
            
            # Se não, aumenta o nonce e tenta de novo
            self.nonce += 1
