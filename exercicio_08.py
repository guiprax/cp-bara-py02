ativos = [
    {"nome": "SRV-WEB01", "tipo": "servidor", "ip": "192.168.1.10", "status": "ativo"},
    {"nome": "PC-RH03", "tipo": "estacao", "ip": "192.168.1.45", "status": "ativo"},
    {"nome": "SW-CORE01", "tipo": "switch", "ip": "192.168.1.1", "status": "inativo"},
]

tipos_validos = ["servidor", "estacao", "switch", "roteador"]
status_validos = ["ativo", "inativo"]


def buscar_por_ip(ip):
    for ativo in ativos:
        if ativo["ip"] == ip:
            return ativo
    return None


def exibir_ativo(ativo):
    print(f"  Nome:   {ativo['nome']}")
    print(f"  Tipo:   {ativo['tipo']}")
    print(f"  IP:     {ativo['ip']}")
    print(f"  Status: {ativo['status']}")


while True:
    print("\n=== Inventário de Ativos ===")
    print("[1] Cadastrar ativo")
    print("[2] Listar ativos")
    print("[3] Buscar por IP")
    print("[4] Alterar status")
    print("[5] Remover ativo")
    print("[6] Sair")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        try:
            nome = input("Nome: ").strip()
            tipo = input(f"Tipo {tipos_validos}: ").strip().lower()
            if tipo not in tipos_validos:
                raise ValueError(f"Tipo inválido. Use: {tipos_validos}")
            ip = input("IP: ").strip()
            if buscar_por_ip(ip):
                raise ValueError("IP já cadastrado!")
            status = input(f"Status {status_validos}: ").strip().lower()
            if status not in status_validos:
                raise ValueError(f"Status inválido. Use: {status_validos}")
            ativos.append({"nome": nome, "tipo": tipo, "ip": ip, "status": status})
            print("Cadastrado!")
        except ValueError as e:
            print(f"Erro: {e}")

    elif opcao == "2":
        if not ativos:
            print("Nenhum ativo cadastrado.")
        else:
            print(f"\nTotal de ativos: {len(ativos)}")
            for i, ativo in enumerate(ativos, 1):
                print(f"\n  [{i}]")
                exibir_ativo(ativo)

    elif opcao == "3":
        ip = input("Digite o IP para buscar: ").strip()
        ativo = buscar_por_ip(ip)
        if ativo:
            print("\nAtivo encontrado:")
            exibir_ativo(ativo)
        else:
            print("Ativo não encontrado")

    elif opcao == "4":
        try:
            ip = input("Digite o IP do ativo: ").strip()
            ativo = buscar_por_ip(ip)
            if not ativo:
                raise ValueError("Ativo não encontrado!")
            novo_status = input(f"Novo status {status_validos}: ").strip().lower()
            if novo_status not in status_validos:
                raise ValueError(f"Status inválido. Use: {status_validos}")
            ativo["status"] = novo_status
            print("Status atualizado!")
        except ValueError as e:
            print(f"Erro: {e}")

    elif opcao == "5":
        try:
            ip = input("Digite o IP do ativo a remover: ").strip()
            ativo = buscar_por_ip(ip)
            if not ativo:
                raise ValueError("Ativo não encontrado!")
            ativos.remove(ativo)
            print("Ativo removido!")
        except ValueError as e:
            print(f"Erro: {e}")

    elif opcao == "6":
        print("Encerrando...")
        break

    else:
        print("Opção inválida!")
