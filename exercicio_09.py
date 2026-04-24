import re

logs = [
    "[2025-02-20 08:15:01] [INFO] Login ok - IP: 192.168.1.10",
    "[2025-02-20 08:15:03] [WARNING] Area restrita - IP: 10.0.0.5",
    "[2025-02-20 08:15:10] [ERROR] Falha auth - IP: 185.220.101.1",
    "[2025-02-20 08:15:15] [INFO] Arquivo acessado - IP: 192.168.1.10",
    "[2025-02-20 08:15:22] [ERROR] Conexao recusada - IP: 185.220.101.1",
    "[2025-02-20 08:15:30] [WARNING] Certificado SSL - IP: 172.16.0.3",
    "[2025-02-20 08:15:35] [ERROR] Falha auth - IP: 10.0.0.5",
    "log malformado sem formato correto",
    "[2025-02-20 08:15:45] [ERROR] Timeout - IP: 185.220.101.1",
    "[2025-02-20 08:15:50] [WARNING] CPU alta - IP: 192.168.1.20",
    "[2025-02-20 08:16:01] [ERROR] Falha auth - IP: 185.220.101.1",
    "[2025-02-20 08:16:05] [INFO] Firewall ok - IP: 192.168.1.10",
]

contagem_niveis = {"INFO": 0, "WARNING": 0, "ERROR": 0}
erros_por_ip = {}
malformados = 0

for log in logs:
    try:
        nivel_match = re.search(r'\[(INFO|WARNING|ERROR)\]', log)
        if not nivel_match:
            raise ValueError("Nível não encontrado")
        
        nivel = nivel_match.group(1)
        
        if nivel not in contagem_niveis:
            raise ValueError("Nível desconhecido")
        
        ip_match = re.search(r'IP: (\d+\.\d+\.\d+\.\d+)', log)
        if not ip_match:
            raise ValueError("IP não encontrado")
        
        ip = ip_match.group(1)
        
        contagem_niveis[nivel] += 1
        
        if nivel == "ERROR":
            if ip in erros_por_ip:
                erros_por_ip[ip] += 1
            else:
                erros_por_ip[ip] = 1

    except (ValueError, IndexError):
        malformados += 1

print("=== Relatório de Logs ===")
print(f"INFO:    {contagem_niveis['INFO']} eventos")
print(f"WARNING: {contagem_niveis['WARNING']} eventos")
print(f"ERROR:   {contagem_niveis['ERROR']} eventos")
print(f"Logs malformados: {malformados}")

if erros_por_ip:
    ip_mais_erros = max(erros_por_ip, key=erros_por_ip.get)
    print(f"\nIP com mais erros: {ip_mais_erros} ({erros_por_ip[ip_mais_erros]} erros)")

    print("\nDetalhamento de erros:")
    for ip, qtd in sorted(erros_por_ip.items(), key=lambda x: x[1], reverse=True):
        erro_texto = "erros" if qtd > 1 else "erro"
        print(f"  {ip} → {qtd} {erro_texto}")
