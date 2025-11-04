def somar(a, b):
    """
    Soma dois números inteiros.
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Entradas devem ser números")
    return a + b

# Este bloco só executa quando você roda o arquivo diretamente
# (ex: python main.py)
# Ele NÃO executa quando o arquivo é importado por um teste
if __name__ == "__main__":
    resultado = somar(5, 10)
    print(f'Hello CI/CD! O resultado da soma é: {resultado}')