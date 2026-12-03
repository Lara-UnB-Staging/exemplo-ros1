# Filtro de IMU para ROS 1

[![Qualidade LARA](https://github.com/Lara-UnB-Staging/exemplo-ros1/actions/workflows/qualidade.yml/badge.svg)](https://github.com/Lara-UnB-Staging/exemplo-ros1/actions/workflows/qualidade.yml)
[![ROS LARA](https://github.com/Lara-UnB-Staging/exemplo-ros1/actions/workflows/ros.yml/badge.svg)](https://github.com/Lara-UnB-Staging/exemplo-ros1/actions/workflows/ros.yml)

Exemplo de projeto **legado** no padrão do LARA: um nó ROS 1 que suaviza a aceleração de uma IMU com média móvel e
publica o resultado. Mostra que usar uma plataforma antiga é permitido, desde que o projeto diga em que versões
funciona e passe pelas mesmas verificações dos projetos novos.

| | |
|---|---|
| **Contexto no LARA** | exemplo da política de repositórios (projeto legado) |
| **Responsável** | equipe do TCC de Engenharia de Software (UnB) |
| **Situação** | ativo |
| **Trabalho relacionado** | — |

## Ambiente testado

| Item | Versão |
|---|---|
| Sistema operacional | Ubuntu 20.04 (contêiner `ros:noetic-ros-base`) |
| ROS | **ROS 1 Noetic**, sem suporte oficial desde 31/05/2025 |
| Python | 3.8 no nó; **Python 2.7** no script `legado/converte_log.py` |
| Placa e firmware | não usa |
| Último teste | 03/12/2026, compilação e testes na integração contínua |

**Por que ROS 1 e Python 2.** O driver da IMU usado no laboratório só existe para ROS 1, e o computador do datalogger
antigo só tem Python 2.7. Migrar para ROS 2 está fora do escopo deste trabalho. Quem for migrar: o nó usa só
`rospy`, um assinante e um publicador, então a troca para `rclpy` é direta.

## Como instalar

Num Ubuntu 20.04 com o ROS Noetic instalado ([guia oficial](https://wiki.ros.org/noetic/Installation/Ubuntu)), ou
num contêiner `ros:noetic-ros-base`:

```bash
mkdir -p ~/catkin_ws/src && cd ~/catkin_ws/src
git clone https://github.com/Lara-UnB-Staging/exemplo-ros1.git filtro_imu
cd ~/catkin_ws && catkin_make
source devel/setup.bash
```

## Como rodar

```bash
roslaunch filtro_imu filtro.launch
```

Para testar sem a IMU, publique leituras à mão em outro terminal:

```bash
rostopic pub -1 /imu/data sensor_msgs/Imu "{linear_acceleration: {x: 0.0, y: 0.3, z: 9.0}}"
```

Testes: `catkin_make run_tests_filtro_imu && catkin_test_results build/test_results`.

## Demonstração

Saída real de `rostopic echo /imu/aceleracao_filtrada` com janela de 3 leituras, depois de publicar
z = 9,0, 9,6 e 10,2 (03/12/2026, contêiner `ros:noetic-ros-base`). Cada valor é a média das leituras até ali:
9,0; (9,0 + 9,6) / 2 = 9,3; (9,0 + 9,6 + 10,2) / 3 = 9,6.

```text
x: 0.0
y: 0.3
z: 9.0
---
x: 0.0
y: 0.3
z: 9.3
---
x: 0.0
y: 0.3
z: 9.6
---
Summary: 3 tests, 0 errors, 0 failures, 0 skipped
```

## Estrutura

| Pasta | O que tem |
|---|---|
| `src/filtro_imu/` | a média móvel, sem depender do ROS (dá para testar sozinha) |
| `scripts/` | o nó ROS |
| `launch/` | arquivo para subir o nó com os parâmetros |
| `test/` | testes da média móvel, rodados pelo catkin |
| `legado/` | script antigo em Python 2.7, mantido como estava |

## Hardware e interfaces

| Item | Detalhe |
|---|---|
| Tópico assinado | `/imu/data` (`sensor_msgs/Imu`) |
| Tópico publicado | `/imu/aceleracao_filtrada` (`geometry_msgs/Vector3`) |
| Parâmetro | `~janela`: quantas leituras entram na média (padrão 10) |

## Como contribuir

Siga o [guia de contribuição do LARA](https://github.com/Lara-UnB-Staging/.github/blob/main/CONTRIBUTING.md).

## Como citar

Use o botão **Cite this repository** (arquivo `CITATION.cff`).

## Licença

[MIT](LICENSE).
