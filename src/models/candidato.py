from typing import Literal


class Candidato:
    # Modelo que representa um candidato na eleição
    
    def __init__(self, nome: str, numero: int, partido: str, estado: str, cargo: Literal['F', 'S', 'P', 'G']):
        self.nome = nome
        self.numero = numero        # Chave de busca principal para o eleitor
        self.partido = partido
        self.estado = estado        
        self.cargo = cargo          # F, S, P ou G
        self.votos = 0              # Contador de votos, iniciando em zero

    def __repr__(self):
        # dunder method para representar o objeto como string
        return f"Candidato(Nome='{self.nome}', Número={self.numero}, Cargo='{self.cargo}', Votos={self.votos})"