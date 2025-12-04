from typing import Dict
from models.candidato import Candidato
import os
import csv
from io import StringIO

def carregar_candidatos(caminho_arquivo: str) -> Dict[str, Candidato]:
    # Lê o arquivo de candidatos e retorna um dicionário (Chave: Cargo-Número)
    
    candidatos_db: Dict[str, Candidato] = {}
    
    if not os.path.exists(caminho_arquivo):
        print(f"Aviso: Arquivo de candidatos não encontrado em {caminho_arquivo}.")
        return candidatos_db

    with open(caminho_arquivo, 'r', encoding='utf-8') as f:
        for linha in f:
            texto = linha.strip()
            if not texto:
                continue

            try:
                # Usa StringIO e csv.reader para tratar as vírgulas dentro da linha de forma segura
                # Embora seu formato seja simples CSV, é uma prática mais robusta.
                reader = csv.reader(StringIO(texto), delimiter=',')
                parts = [p.strip() for p in next(reader)]
                
                # Desempacota os 5 campos esperados
                nome, numero_str, partido, estado, cargo, *resto = parts
                
                # Conversão e criação da Chave Composta
                numero = int(numero_str)
                chave = f"{cargo.upper()}-{numero}" # Ex: "P-15" ou "F-7321"
                
                # Cria a instância da classe Candidato
                candidato = Candidato(nome, numero, partido, estado, cargo)
                
                # Adiciona o objeto ao dicionário
                candidatos_db[chave] = candidato
                
            except Exception as e:
                print(f"Aviso: Linha inválida no arquivo de candidatos: '{texto}'. Erro: {e}")
                continue
            
    return candidatos_db