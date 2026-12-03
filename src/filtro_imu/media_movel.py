"""Média móvel de tamanho fixo, sem depender do ROS (pode ser testada sozinha)."""

from collections import deque


class MediaMovel:
    """Guarda as últimas ``tamanho`` leituras e devolve a média delas.

    Args:
        tamanho: Quantas leituras entram na média. Precisa ser 1 ou mais.

    Raises:
        ValueError: Se ``tamanho`` for menor que 1.
    """

    def __init__(self, tamanho):
        if tamanho < 1:
            raise ValueError("o tamanho da média móvel precisa ser 1 ou mais")
        self._janela = deque(maxlen=tamanho)

    def adicionar(self, valor):
        """Acrescenta uma leitura e devolve a média atualizada.

        Args:
            valor: Leitura nova (por exemplo, aceleração em m/s²).

        Returns:
            Média das leituras guardadas, incluindo a nova.
        """
        self._janela.append(valor)
        return sum(self._janela) / len(self._janela)
