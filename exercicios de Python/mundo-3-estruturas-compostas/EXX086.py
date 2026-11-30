from random import randint
from time import sleep
from operator import itemgetter
placar = {}
for jogada in range(1, 5):
    placar[f'jogador{jogada}'] = randint(1, 6)
    sleep(1)
    print(f"Jogador {jogada} tirou {placar[f'jogador{jogada}']}")
print('-=' * 20)
print('== RANKING DOS JOGADORES ==')
for i, (jogador, valor) in enumerate(sorted(placar.items(), key=itemgetter(1), reverse=True), start=1):
    print(f'{i}º lugar: {jogador} com {valor}.')
    sleep(1)