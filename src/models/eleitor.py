class Eleitor:
    # Modelo que representa um eleitor apto a votar
    
    def __init__(self, nome: str, rg: str, titulo_eleitor: str, municipio: str, estado: str):
        self.nome = nome
        self.rg = rg
        self.titulo_eleitor = titulo_eleitor # Chave de busca principal para validação
        self.municipio = municipio
        self.estado = estado                 
        self.votou = False                   # Flag para evitar voto duplicado

    def __repr__(self):
        # dunder method para representar o objeto como string
        return f"Eleitor(Nome='{self.nome}', Título='{self.titulo_eleitor}', Votou={self.votou})"