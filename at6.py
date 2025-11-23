userInput = input("Digite seu salário: ")
while True:
    try:
        userInput = float(userInput)
        break
    except:
        userInput= input("Você digitou em um formato invalido! Tente novamente: ")

print(f"O seu salário com reajuste fica: {userInput + (userInput / 100 * 10)}")