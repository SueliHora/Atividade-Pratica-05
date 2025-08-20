import string

def verificar_palindromo(texto: str) -> str:
    """
    Verifica se uma palavra ou frase é um palíndromo.

    Parâmetros:
        texto (str): A palavra ou frase a ser verificada.

    Retorna:
        str: "Sim" se for um palíndromo, "Não" caso contrário.
    """
    # 1. Deixar tudo minúsculo e remover espaços e pontuação
    texto_limpo = ""
    for char in texto.lower():
        if char.isalnum(): # isalnum() checa se o caractere é letra ou número
            texto_limpo += char
            
    # 2. Compara o texto limpo com sua versão invertida
    if texto_limpo == texto_limpo[::-1]:
        return "Sim"
    else:
        return "Não"

# --- Interação com o usuário ---
frase_usuario = input("Digite uma palavra ou frase para verificar se é um palíndromo: ")

# Chama a função e imprime o resultado
resultado = verificar_palindromo(frase_usuario)
print(f'É um palíndromo? {resultado}')

# Exemplos clássicos:
# print(verificar_palindromo("Anotaram a data da maratona")) # Deve retornar Sim
# print(verificar_palindromo("ovo")) # Deve retornar Sim
# print(verificar_palindromo("python")) # Deve retornar Não