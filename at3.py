userInput = input("Digite um número: ")
while True:
    try:
        userInput = int(userInput)
        break
    except:
        userInput= input("Você digitou número inválido! Tente novamente: ")
print(f"Valor digitado: {userInput}, O dobro é {userInput * 2} o triplo é {userInput * 3} e a metade é {userInput / 2}")