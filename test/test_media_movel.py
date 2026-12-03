"""Testes da média móvel, rodados pelo catkin (catkin_add_nosetests) na integração contínua."""

import unittest

from filtro_imu.media_movel import MediaMovel


class TesteMediaMovel(unittest.TestCase):
    """Confere a média com a janela cheia, incompleta e inválida."""

    def test_janela_incompleta_usa_o_que_tem(self):
        """Com menos leituras que o tamanho, a média usa só as que chegaram."""
        filtro = MediaMovel(4)
        filtro.adicionar(2.0)
        self.assertAlmostEqual(filtro.adicionar(4.0), 3.0)

    def test_janela_cheia_descarta_a_mais_antiga(self):
        """Com a janela cheia, a leitura mais antiga sai da conta."""
        filtro = MediaMovel(2)
        for valor in (1.0, 3.0):
            filtro.adicionar(valor)
        self.assertAlmostEqual(filtro.adicionar(5.0), 4.0)

    def test_tamanho_invalido(self):
        """Tamanho zero não faz sentido e precisa avisar."""
        with self.assertRaises(ValueError):
            MediaMovel(0)


if __name__ == "__main__":
    unittest.main()
