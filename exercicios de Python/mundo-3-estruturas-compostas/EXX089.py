lista = []
resposta = ""
média_idade = 0
while resposta not in ["n", "nao", "não"]:
    dados = {}
    dados["nome"] = input("Nome: ")
    dados["idade"] = int(input("idade: "))
    dados["sexo"] = input("SEXO [M/F]: ").lower()
    while dados["sexo"] not in ["m", "f"]:
        dados["sexo"] = input("SEXO [M/F]: ").lower()
    resposta = ""
    while resposta not in ["s", "sim", "n", "nao", "não"]:
        resposta = input("Quer continuar? [S/N]:  ").lower()
    lista.append(dados)
    média_idade += dados["idade"]
print("-=" * 30)
print(f"- O grupo tem {len(lista)} pessoas.")
print(f"- A média de idade do grupo é de {média_idade / len(lista):.2f} anos.")
print("- As mulheres cadastradas foram: ", end="")
for p in lista:
    if p["sexo"] == "f":
        print(f"{p['nome']} ", end="")
print()
print("- Lista de pessoas que estão acima da média:")
for p in lista:
    if p["idade"] > (média_idade / len(lista)):
        print(f"""Nome = {p['nome']}
        idade = {p['idade']}
        sexo = {p['sexo']}""")
print("<< ENCERRADO >>")