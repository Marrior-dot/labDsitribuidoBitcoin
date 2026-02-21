import hashlib
import json
import time
class Transacao:
    def __init__(self, index, origem, destino, valor, mensagem=""):
        self.index = index  #
        self.remetente = origem
        self.destinatario = destino
        self.valor = valor
        self.timestamp = time.time()
        self.mensagem = mensagem  # Campo opcional para notas (ex: "Pagamento aluguel")
        
    def to_dict(self):
        """Converte o objeto para um dicionário para facilitar a criação do Hash."""
        return {
            "remetente": self.remetente,
            "destinatario": self.destinatario,
            "valor": self.valor,
            "mensagem": self.mensagem
        }

    def __repr__(self):
        """Define como a transação aparece quando dermos um 'print'."""
        return f"<{self.remetente} -> {self.destinatario}: {self.valor}>"