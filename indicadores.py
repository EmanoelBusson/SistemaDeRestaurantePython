"""Exporta indicadores agregados de restaurantes, sem dados pessoais."""
import csv
from pathlib import Path
from modelos.restaurante import Restaurante

def exportar_indicadores(destino, restaurantes=None):
    registros = Restaurante.restaurantes if restaurantes is None else restaurantes
    with Path(destino).open("w", encoding="utf-8-sig", newline="") as arquivo:
        writer = csv.writer(arquivo)
        writer.writerow(["restaurante", "categoria", "ativo", "quantidade_avaliacoes", "media_avaliacoes"])
        for restaurante in registros:
            media = restaurante.media_avaliacoes
            # Impede interpretação de nomes/categorias como fórmulas em planilhas.
            def texto(valor):
                return "'" + valor if valor.lstrip().startswith(("=", "+", "-", "@")) else valor
            writer.writerow([texto(restaurante._nome), texto(restaurante._categoria),
                             int(restaurante._ativo), len(restaurante._avaliacao),
                             "" if media == "-" else media])
