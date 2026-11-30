from datetime import date
dados = {}
data_atual = date.today().year
dados['nome'] = input("Digite seu nome:")
ano_nascimento = int(input("Digite o ano de nascimento:"))
dados['idade'] = data_atual - ano_nascimento
carteira = int(input("Digite sua carteira de trabalho (0 se não tiver):"))
if carteira != 0:
    dados['numero_carteira'] = carteira
    if dados['numero_carteira'] != 0:
        dados['ano_contratacao'] = int(input("Digite o ano de contratação:"))
        dados['salario'] = float(input("Digite o salário:"))
else:
    dados['numero_carteira'] = 0
if dados['numero_carteira'] != 0:
    tempo_trabalhado = data_atual - dados['ano_contratacao']
    dados['aposentadoria'] = dados['idade'] + (35 - tempo_trabalhado)
print("-=" * 30)
for r, v in dados.items():
    print(f"{r} tem o valor {v}")