alunos = [
    ("Carlos", 8.5),
    ("Ana", 9.2),
    ("Bruno", 6.0),
    ("Diana", 7.8),
    ("Eduardo", 4.5),
]

maior_nome, maior_nota = alunos[0]
menor_nome, menor_nota = alunos[0]
soma = 0

for nome, nota in alunos:
    soma += nota
    if nota > maior_nota:
        maior_nota = nota
        maior_nome = nome
    if nota < menor_nota:
        menor_nota = nota
        menor_nome = nome

media = soma / len(alunos)

print("=== Relatório de Notas ===")
print(f"Maior nota: {maior_nome} - {maior_nota}")
print(f"Menor nota: {menor_nome} - {menor_nota}")
print(f"Média da turma: {media:.1f}")
print()
print("Alunos acima da média:")
for nome, nota in alunos:
    if nota > media:
        print(f"  - {nome}: {nota}")
