dados = {}
lista_gols = []
dados['nome'] = input('Nome do Jogador: ')
dados['partidas'] = int(input(f'Quantas partidas {dados["nome"]} jogou?: '))
for c in range(1, dados['partidas'] + 1):
    lista_gols.append(int(input(f'Quantos gols {dados["nome"]} fez na partida {c}?: ')))
dados['gols'] = lista_gols[:]
print('-=' * 30)
print(f"o jogador {dados['nome']} jogou {dados['partidas']} partidas.")
for partida, golz in enumerate(dados['gols'], start=1):
    print(f" -> Na partida {partida}, ele fez {golz} gols.")
dados['total_gols'] = sum(dados['gols'])
print(f"Foi um total de {dados['total_gols']} gols.")
