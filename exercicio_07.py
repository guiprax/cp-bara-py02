operacoes_validas = ["+", "-", "*", "/"]

while True:
    try:
        entrada1 = input("Número 1 (ou 'sair'): ").strip()
        if entrada1.lower() == "sair":
            print("Encerrando calculadora.")
            break

        num1 = float(entrada1)
        num2 = float(input("Número 2: ").strip())
        operacao = input("Operação: ").strip()

        if operacao not in operacoes_validas:
            raise ValueError(f"Operação '{operacao}' não suportada. Use +, -, * ou /")

        if operacao == "+":
            resultado = num1 + num2
        elif operacao == "-":
            resultado = num1 - num2
        elif operacao == "*":
            resultado = num1 * num2
        elif operacao == "/":
            resultado = num1 / num2

    except ValueError as e:
        if "could not convert" in str(e) or "invalid literal" in str(e):
            print("Erro: Digite apenas números!")
        else:
            print(f"Erro: {e}")
    except ZeroDivisionError:
        print("Erro: Divisão por zero!")
    else:
        print(f"Resultado: {resultado:.2f}")
    finally:
        print("Operação processada.\n")
