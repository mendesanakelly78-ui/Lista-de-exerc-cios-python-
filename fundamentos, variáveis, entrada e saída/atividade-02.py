#01: Fundamentos, variáveis, entrada e saída.
#atividade 2: Ler e Converter
n1=input("digite o primeiro número:")
n2=input("digite o segundo número:")
resultado= n1 + n2
print("Resultado:", resultado)
# Sem a conversão o input recebe os dados como texto, por isso o operador junta os números ao invés de realizar a operaçâo.3
n1=int(input('Digite o primeiro número:'))
n2=int(input('Digite o segundo número:'))
resultado=n1 + n2
print("Resultado:", resultado)
# Com a conversão, o input recebe os dados como números inteiros, e o operador realiza a operação.