import csv
import tempfile
import unittest
from pathlib import Path
from modelos.restaurante import Restaurante
from indicadores import exportar_indicadores

class IndicadoresTests(unittest.TestCase):
    def setUp(self):
        Restaurante.restaurantes.clear()

    def test_exporta_agregados_sem_cliente(self):
        a = Restaurante("=Teste", "Café")
        a.receber_avaliacao("cliente privado", 4)
        a.receber_avaliacao("outro", 2)
        a.alternar_estado()
        b = Restaurante("Vazio", "Café")
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "dados.csv"
            exportar_indicadores(caminho, [a, b])
            with caminho.open(encoding="utf-8-sig", newline="") as arquivo:
                linhas = list(csv.DictReader(arquivo))
            self.assertEqual(linhas[0]["restaurante"], "'=Teste")
            self.assertEqual(linhas[0]["quantidade_avaliacoes"], "2")
            self.assertEqual(linhas[0]["media_avaliacoes"], "3.0")
            self.assertEqual(linhas[0]["ativo"], "1")
            self.assertEqual(linhas[1]["media_avaliacoes"], "")
            self.assertNotIn("cliente privado", caminho.read_text(encoding="utf-8-sig"))
