import unittest
from modelos.restaurante import Restaurante

class RestauranteTests(unittest.TestCase):
    def setUp(self):
        Restaurante.restaurantes.clear()
        self.restaurante = Restaurante("praça", "Gourmet")

    def test_media_sem_avaliacoes(self):
        self.assertEqual(self.restaurante.media_avaliacoes, "-")

    def test_media_das_notas(self):
        for nota in (5, 4, 2):
            self.restaurante.receber_avaliacao("cliente", nota)
        self.assertEqual(self.restaurante.media_avaliacoes, 3.7)

    def test_fora_da_escala(self):
        for nota in (-1, 6, 10):
            self.restaurante.receber_avaliacao("cliente", nota)
        self.assertEqual(self.restaurante.media_avaliacoes, "-")

    def test_entradas_invalidas(self):
        for nota in (None, "5", True, float("nan"), float("inf")):
            self.restaurante.receber_avaliacao("cliente", nota)
        self.assertEqual(self.restaurante.media_avaliacoes, "-")

    def test_status(self):
        estado = self.restaurante.ativo
        self.restaurante.alternar_estado()
        self.assertNotEqual(self.restaurante.ativo, estado)
        self.restaurante.alternar_estado()
        self.assertEqual(self.restaurante.ativo, estado)

if __name__ == "__main__":
    unittest.main()
