#!/usr/bin/env python3
"""Nó ROS que suaviza a aceleração de uma IMU.

Assina ``/imu/data`` (``sensor_msgs/Imu``) e publica em ``/imu/aceleracao_filtrada``
(``geometry_msgs/Vector3``) a média móvel da aceleração linear nos três eixos. O tamanho
da janela vem do parâmetro privado ``~janela`` (padrão 10 leituras).
"""

import rospy
from geometry_msgs.msg import Vector3
from sensor_msgs.msg import Imu

from filtro_imu.media_movel import MediaMovel


class NoFiltro:
    """Liga a assinatura da IMU à publicação da aceleração filtrada."""

    def __init__(self):
        janela = rospy.get_param("~janela", 10)
        self._filtros = [MediaMovel(janela) for _ in range(3)]
        self._saida = rospy.Publisher("/imu/aceleracao_filtrada", Vector3, queue_size=10)
        rospy.Subscriber("/imu/data", Imu, self.ao_receber)

    def ao_receber(self, msg):
        """Filtra a aceleração de uma mensagem da IMU e publica o resultado.

        Args:
            msg: Mensagem ``sensor_msgs/Imu`` recebida.
        """
        a = msg.linear_acceleration
        x, y, z = (f.adicionar(v) for f, v in zip(self._filtros, (a.x, a.y, a.z)))
        self._saida.publish(Vector3(x, y, z))


if __name__ == "__main__":
    rospy.init_node("filtro_imu")
    NoFiltro()
    rospy.spin()
