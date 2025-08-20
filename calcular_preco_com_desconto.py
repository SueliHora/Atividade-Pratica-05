def calcular_preco_com_desconto():
    """
    Calcula o preço final de um produto após aplicar um desconto percentual.
    """
    print("--- Calculadora de Preço com Desconto ---")
    try:
        # Pede os valores ao usuário
        preco_original = float(input("Digite o preço original do produto: R$ "))
        percentual_desconto = float(input("Digite o percentual de desconto (ex: 20 para 20%): "))
        
        # Valida se os valores são positivos
        if preco_original < 0 or percentual_desconto < 0:
            print("Erro: Os valores não podem ser negativos.")
            return

        # 1. Calcula o valor do desconto
        valor_do_desconto = (preco_original * percentual_desconto) / 100
        
        # 2. Calcula o preço final
        preco_final = preco_original - valor_do_desconto

        # 3. Exibe o resultado formatado
        print("\n--- Resumo do Cálculo ---")
        print(f"Preço Original: R$ {preco_original:.2f}")
        print(f"Desconto de {percentual_desconto}%: R$ {valor_do_desconto:.2f}")
        print(f"Preço Final com Desconto: R$ {preco_final:.2f}")

    except ValueError:
        print("Erro: Por favor, digite valores numéricos válidos.")

# Chama a função principal
calcular_preco_com_desconto()