number = int(input("enter the number to check if it is prime no. or not: "))

isPrime= True


if number >=1:
    for i in range(2, number):
        if (number%i)==0:
            isPrime= False
            break
        else:
            isPrime= True
if isPrime:
    print(number, " is a prime number")
else:
    print(number, " is not a prime number")


