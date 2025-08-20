def calcular_gorjeta(valor_conta: float, porcentagem_gorjeta: float) -> float:
    """
    Calcula o valor da gorjeta baseado no total da conta e na porcentagem desejada.

    Parâmetros:
        valor_conta (float): O valor total da conta.
        porcentagem_gorjeta (float): A porcentagem da gorjeta (ex: 10 para 10%).

    Retorna:
        float: O valor da gorjeta a ser pago.
    """
    gorjeta = (valor_conta * porcentagem_gorjeta) / 100
    return gorjeta

# --- Interação com o usuário ---
try:
    conta = float(input("Digite o valor total da conta: R$ "))
    porcentagem = float(input("Digite a porcentagem da gorjeta que deseja deixar (ex: 15): "))

    # Chama a função para obter o valor da gorjeta
    valor_final_gorjeta = calcular_gorjeta(conta, porcentagem)

    # Exibe o resultado formatado para duas casas decimais
    print(f"O valor da gorjeta a ser deixado é: R$ {valor_final_gorjeta:.2f}")

except ValueError:
    print("Erro: Por favor, digite valores numéricos válidos.")