vogais = "aeiouAEIOU"

testes = [
    "Python para Seguranca",
    "Hello World 123!",
    "aeiou",
    "",
]

for frase in testes:
    total_vogais = 0
    total_consoantes = 0

    for char in frase:
        if char.isalpha():
            if char in vogais:
                total_vogais += 1
            else:
                total_consoantes += 1

    print(f'Frase: "{frase}"')
    print(f"Vogais: {total_vogais}")
    print(f"Consoantes: {total_consoantes}")
    print()
