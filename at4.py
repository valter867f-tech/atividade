userInput1 = input("Digite o primeiro número: ")
while True:
    try:
        userInput1 = float(userInput1)
        break
    except:
        userInput1 = input("Você digitou número inválido! Tente novamente: ")

userInput2 = input("Digite o segundo número: ")
while True:
    try:
        userInput2 = float(userInput2)
        break
    except:
        userInput2 = input("Você digitou número inválido! Tente novamente: ")

userInput3 = input("Digite o terceiro número: ")
while True:
    try:
        userInput3 = float(userInput3)
        break
    except:
        userInput3 = input("Você digitou número inválido! Tente novamente: ")

result = (userInput1 + userInput2 + userInput3) / 3

print(f"O resultado é: {result}")