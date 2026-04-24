texto = "o gato viu o rato e o rato viu o gato e o gato correu"

palavras = texto.lower().split()
contagem = {}

for palavra in palavras:
    if palavra in contagem:
        contagem[palavra] += 1
    else:
        contagem[palavra] = 1

ordenado = sorted(contagem.items(), key=lambda x: x[1], reverse=True)

print("=== Contagem de Palavras ===")
for palavra, quantidade in ordenado:
    vez_texto = "vez" if quantidade == 1 else "vezes"
    print(f'"{palavra}" → {quantidade} {vez_texto}')

palavra_mais_frequente, maior_contagem = ordenado[0]
print(f'\nPalavra mais frequente: "{palavra_mais_frequente}" ({maior_contagem} vezes)')
print(f"Total de palavras únicas: {len(contagem)}")
