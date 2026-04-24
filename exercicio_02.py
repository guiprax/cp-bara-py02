especiais = "!@#$%&*"

testes = ["abc", "abcdefgh", "Abcdefgh", "Abcdefg1", "Cyber@2024"]

for senha in testes:
    print(f"Testando senha: {senha}")

    while True:
        problemas = []

        if len(senha) < 8:
            problemas.append("Falta mínimo de 8 caracteres")
        if not any(c.isupper() for c in senha):
            problemas.append("Falta pelo menos 1 letra maiúscula")
        if not any(c.islower() for c in senha):
            problemas.append("Falta pelo menos 1 letra minúscula")
        if not any(c.isdigit() for c in senha):
            problemas.append("Falta pelo menos 1 número")
        if not any(c in especiais for c in senha):
            problemas.append("Falta pelo menos 1 caractere especial (!@#$%&*)")

        if not problemas:
            print("Senha válida!")
            break
        else:
            print("Senha inválida! Problemas encontrados:")
            for problema in problemas:
                print(f"  - {problema}")
            break

    print()
