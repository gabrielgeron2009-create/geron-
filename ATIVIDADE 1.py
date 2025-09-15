ATIVIDADE 1
def verificar_consumo(nome, km, litros):
    consumo_medio = km / litros
    
    if consumo_medio >= 15:
        classificacao = "Econômico"
    elif 10 <= consumo_medio < 15:
        classificacao = "Regular"
    else:
        classificacao = "Alto consumo"
    
    return consumo_medio, classificacao

# Solicitar dados ao usuário
nome = input("Informe o nome do motorista: ")
km = float(input("Informe a quantidade de quilômetros percorridos: "))
litros = float(input("Informe a quantidade de litros de combustível gastos: "))

# Chamar a função e mostrar o resultado
consumo_medio, classificacao = verificar_consumo(nome, km, litros)
print(f"{nome}, o consumo médio foi de {consumo_medio:.2f} km/l e a classificação é: {classificacao}.")

 ATIVIDADE 2
def calcular_imc(nome, peso, altura):
    imc = peso / (altura ** 2)
    
    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif 18.5 <= imc <= 24.9:
        classificacao = "Peso normal"
    elif 25 <= imc <= 29.9:
        classificacao = "Sobrepeso"
    else:
        classificacao = "Obesidade"
    
    return imc, classificacao

# Solicitar dados ao usuário
nome = input("Informe o nome da pessoa: ")
peso = float(input("Informe o peso (em kg): "))
altura = float(input("Informe a altura (em metros): "))

# Chamar a função e mostrar o resultado
imc, classificacao = calcular_imc(nome, peso, altura)
print(f"{nome}, seu IMC é {imc:.2f} e sua classificação é: {classificacao}.")

ATIVIDADE 3
def verificar_velocidade(nome, velocidade):
    if velocidade <= 80:
        classificacao = "Dentro do limite"
    elif 81 <= velocidade <= 100:
        classificacao = "Acima do limite (leve)"
    else:
        classificacao = "Acima do limite (grave)"
    
    return classificacao

# Solicitar dados ao usuário
nome = input("Informe o nome do motorista: ")
velocidade = float(input("Informe a velocidade registrada (em km/h): "))

# Chamar a função e mostrar o resultado
classificacao = verificar_velocidade(nome, velocidade)
print(f"{nome}, a velocidade registrada foi de {velocidade} km/h e você está: {classificacao}.")

ATIVIDADE 4
def somar_numeros(num1, num2):
    return num1 + num2

# Solicitar dados ao usuário
num1 = float(input("Informe o primeiro número: "))
num2 = float(input("Informe o segundo número: "))

# Chamar a função e mostrar o resultado
resultado = somar_numeros(num1, num2)
print(f"A soma dos números é: {resulta
