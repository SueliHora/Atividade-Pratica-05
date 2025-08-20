from datetime import datetime

def calcular_dias_de_vida():
    """
    Calcula quantos dias uma pessoa viveu com base na sua data de nascimento.
    """
    print("--- Calculadora de Dias de Vida ---")
    
    # Pede a data de nascimento ao usuário
    data_nascimento_str = input("Digite sua data de nascimento (no formato DD/MM/AAAA): ")
    
    try:
        # Converte a string da data para um objeto datetime
        formato_data = "%d/%m/%Y"
        data_nascimento = datetime.strptime(data_nascimento_str, formato_data)
        
        # Pega a data e hora atuais
        data_hoje = datetime.now()
        
        # Calcula a diferença entre as duas datas
        diferenca = data_hoje - data_nascimento
        
        # Exibe o número de dias do objeto de diferença (timedelta)
        print(f"Você está vivo há {diferenca.days} dias. Parabéns!")

    except ValueError:
        print("Erro: Formato de data inválido. Por favor, use o formato DD/MM/AAAA.")

# Chama a função principal
calcular_dias_de_vida()
