userInput1 = input("Digite o primeiro número: ")


while True:
    try:
        value1 = float(userInput1)
        break
    except:
        userInput1 = input("Você digitou um valor invaldo! Tente novamente: ")
userInput2 = input("Digite o segundo número: ")
while True:
    try:
        value2 = float(userInput2)
        break
    except:
        userInput2= input("Você digitou um valor invaldo! Tente novamente: ")
operations = {
    1: "SOMA",
    2: "SUBTRAÇÂO",
    3: "MULTIPLICAÇÂO",
    4: "DIVISÂO"
}
print("1- Soma\n2- Subtração\n3- Multiplicação\n4- Divisão")
userOperation = input("Qual operação deseja fazer?: ")
while True:
    try:
        operation = int(userOperation)
        if operation > 4: 
            raise Exception("Valor invalido")
        break
    except:
        userOperation= input("Você digitou uma operação invalda! Tente novamente: ")
def switch(value):
    match value:
        case 1:
            return value1 + value2
        case 2:
            return value1 - value2
        case 3:
            return value1 * value2
        case 4:
            return value1 / value2, value1 % value2
result = switch(operation)
if operations[operation] == "DIVISÂO":
    print(f"O valor da {operations[operation].lower()} é: {result[0]} é a sobra é {result[1]}")
else:
    print(f"O valor da {operations[operation].lower()} é: {result}")