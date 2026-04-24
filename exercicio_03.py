ips = ["192.168.1.1", "10.0.0.5", "172.16.0.3"]

while True:
    print("\n=== Gerenciador de IPs ===")
    print("[1] Adicionar IP")
    print("[2] Remover IP")
    print("[3] Listar todos")
    print("[4] Buscar IP")
    print("[5] Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        novo_ip = input("Digite o IP para adicionar: ").strip()
        if novo_ip in ips:
            print("IP já existe na lista!")
        else:
            ips.append(novo_ip)
            print("IP adicionado!")

    elif opcao == "2":
        ip_remover = input("Digite o IP para remover: ").strip()
        if ip_remover in ips:
            ips.remove(ip_remover)
            print("IP removido!")
        else:
            print("IP não encontrado na lista!")

    elif opcao == "3":
        if not ips:
            print("Lista vazia.")
        else:
            print("\nIPs cadastrados:")
            for i, ip in enumerate(ips, 1):
                print(f"  {i}. {ip}")

    elif opcao == "4":
        ip_busca = input("Digite o IP para buscar: ").strip()
        if ip_busca in ips:
            posicao = ips.index(ip_busca) + 1
            print(f"IP encontrado na posição {posicao}")
        else:
            print("IP não encontrado")

    elif opcao == "5":
        print("Encerrando...")
        break

    else:
        print("Opção inválida! Digite um número de 1 a 5.")
