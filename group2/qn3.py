# to guess a number between 1 to 9
while True:
    number = int(input("Please enter a number: "))
    if 1<=number<=9:
        print("well guessed")
        break
    else:
        print("please enter a number between 1 and 9")