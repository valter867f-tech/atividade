userInput = input("Digite um número: ")
while True:
    try:
        userInput = int(userInput)
        break
    except:
        userInput= input("Você digitou um número invalido! Tente novamente: ")

result = userInput % 2
if result == 0:
    print("O número e par")
else:
    print("O número e impar")