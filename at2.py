userInput = input("Digite um número: ")
while True:
    try:
        userInput = int(userInput)
        break
    except:
        userInput= input("Você digitou número inválido! Tente novamente: ")

print(f"O antecessor e o sucessor do número {userInput} é {userInput - 1} e o sucessor é {userInput + 1}")