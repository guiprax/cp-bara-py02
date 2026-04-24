import random

senhas = {
    "gmail": "MinhaS3nha!",
    "github": "Dev@2024Seguro",
    "banco_dados": "db123",
}

caracteres = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%&*"
especiais = "!@#$%&*"


def avaliar_forca(senha):
    if len(senha) < 8:
        return "Fraca"
    tem_maiuscula = any(c.isupper() for c in senha)
    tem_minuscula = any(c.islower() for c in senha)
    tem_numero = any(c.isdigit() for c in senha)
    tem_especial = any(c in especiais for c in senha)
    if tem_maiuscula and tem_minuscula and tem_numero and tem_especial:
        return "Forte"
    return "Média"


def gerar_senha(tamanho):
    nova_senha = ""
    for _ in range(tamanho):
        nova_senha += random.choice(caracteres)
    return nova_senha


while True:
    print("\n=== Gerenciador de Senhas ===")
    print("[1] Cadastrar senha")
    print("[2] Listar serviços")
    print("[3] Buscar senha por serviço")
    print("[4] Gerar senha aleatória")
    print("[5] Avaliar força de todas as senhas")
    print("[6] Exportar relatório")
    print("[7] Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        try:
            servico = input("Nome do serviço: ").strip().lower()
            if not servico:
                raise ValueError("Nome do serviço não pode ser vazio!")
            if servico in senhas:
                raise ValueError("Serviço já cadastrado!")
            senha = input("Senha: ").strip()
            if not senha:
                raise ValueError("Senha não pode ser vazia!")
            forca = avaliar_forca(senha)
            senhas[servico] = senha
            print(f"Cadastrado! Força: {forca}")
        except ValueError as e:
            print(f"Erro: {e}")

    elif opcao == "2":
        if not senhas:
            print("Nenhum serviço cadastrado.")
        else:
            print(f"\nServiços cadastrados ({len(senhas)}):")
            for i, servico in enumerate(senhas, 1):
                print(f"  {i}. {servico}")

    elif opcao == "3":
        try:
            servico = input("Nome do serviço: ").strip().lower()
            if servico not in senhas:
                raise KeyError("Serviço não encontrado!")
            print(f"Serviço: {servico}")
            print(f"Senha:   {senhas[servico]}")
            print(f"Força:   {avaliar_forca(senhas[servico])}")
        except KeyError as e:
            print(f"Erro: {e}")

    elif opcao == "4":
        try:
            tamanho = int(input("Tamanho da senha: ").strip())
            if tamanho < 1:
                raise ValueError("O tamanho deve ser maior que zero!")
            nova_senha = gerar_senha(tamanho)
            print(f"Senha gerada: {nova_senha}")
            print(f"Força: {avaliar_forca(nova_senha)}")
        except ValueError as e:
            if "invalid literal" in str(e):
                print("Erro: Digite um número inteiro válido!")
            else:
                print(f"Erro: {e}")

    elif opcao == "5":
        if not senhas:
            print("Nenhuma senha cadastrada.")
        else:
            print("\n=== Avaliação de Força das Senhas ===")
            for servico, senha in senhas.items():
                forca = avaliar_forca(senha)
                print(f"  {servico}: {forca}")

    elif opcao == "6":
        try:
            with open("senhas_relatorio.txt", "w", encoding="utf-8") as arquivo:
                arquivo.write("=== Relatório de Senhas ===\n\n")
                for servico, senha in senhas.items():
                    forca = avaliar_forca(senha)
                    arquivo.write(f"Serviço: {servico}\n")
                    arquivo.write(f"Senha:   {senha}\n")
                    arquivo.write(f"Força:   {forca}\n")
                    arquivo.write("-" * 30 + "\n")
            print("Relatório exportado com sucesso!")
        except IOError as e:
            print(f"Erro ao exportar: {e}")

    elif opcao == "7":
        print("Encerrando...")
        break

    else:
        print("Opção inválida! Digite um número de 1 a 7.")
