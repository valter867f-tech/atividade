userInput = input("Digite um número: ")
while True:
    try:
        userInput = float(userInput)
        break
    except:
        userInput= input("Você digitou número inválido! Tente novamente: ")

print(f"O valor {userInput}.\ncom 10% de desconto fica: {userInput - (userInput / 100 * 10)}.\nCom 20% de desconto fica: {userInput - (userInput / 100 * 20)}.\nCom 50% de desconto fica: {userInput - (userInput / 100 * 50)}")