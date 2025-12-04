import os
from typing import List, Optional

from services.leitura_de_candidatos import carregar_candidatos
from models.candidato import Candidato


def _caminho_arquivo_candidatos() -> str:
	base = os.path.dirname(__file__)
	# arquivos/candidatos.txt
	return os.path.abspath(os.path.join(base, '..', 'arquivos', 'candidatos.txt'))


def carregar_candidatos() -> List[Candidato]:
	caminho = _caminho_arquivo_candidatos()
	candidatos_dict = carregar_candidatos(caminho)
	return list(candidatos_dict.values())


def mostrar_candidatos(candidatos: List[Candidato]) -> None:
	print('\nCandidatos disponíveis:')
	for c in candidatos:
		print(f"{c.numero} — {c.nome} ({c.partido}) — {c.estado} — Cargo: {c.cargo}")


def encontrar_por_numero(candidatos: List[Candidato], numero: int) -> Optional[Candidato]:
	for c in candidatos:
		if c.numero == numero:
			return c
	return None


def salvar_resultados(candidatos: List[Candidato]) -> None:
	base = os.path.dirname(__file__)
	caminho = os.path.abspath(os.path.join(base, '..', 'arquivos', 'resultados.txt'))
	with open(caminho, 'w', encoding='utf-8') as f:
		for c in sorted(candidatos, key=lambda x: -x.votos):
			f.write(f"{c.numero},{c.nome},{c.partido},{c.estado},{c.cargo},{c.votos}\n")


def run() -> None:
	candidatos = carregar_candidatos()
	if not candidatos:
		print('Nenhum candidato encontrado. Verifique o arquivo de dados em `arquivos/`.')
		return

	print('Bem-vindo à urna eletrônica (modo console)')
	while True:
		mostrar_candidatos(candidatos)
		entrada = input("Digite o número do candidato para votar (ou 'fim' para encerrar): ").strip()
		if entrada.lower() == 'fim':
			break
		if not entrada.isdigit():
			print('Entrada inválida — digite somente o número do candidato.')
			continue
		numero = int(entrada)
		c = encontrar_por_numero(candidatos, numero)
		if c is None:
			print('Número de candidato não encontrado.')
			continue
		c.votos += 1
		print(f'Voto computado para {c.nome}!')

	print('\nApuração final:')
	for c in sorted(candidatos, key=lambda x: -x.votos):
		print(f"{c.nome} ({c.numero}) — Votos: {c.votos}")

	salvar_resultados(candidatos)
	print('Resultados salvos em `arquivos/resultados.txt`.')

