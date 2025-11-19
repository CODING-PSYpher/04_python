while True:
    number = int(input("guess the number: "))
    if 1<= number <=10:
        print("you guessed it right!")
        break
    else:
        print("try again!")