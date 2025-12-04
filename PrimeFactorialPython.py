#Prime number check
def Prime():
    number = int(input("Enter number: "))
    isPrime = True
    if number < 1:
        print("Negative numbers and zero are not prime")
    for i in range(2, number):
        if number % i == 0:
            isPrime = False
            break
    if isPrime:
        print("Prime.")
    else:
        print("Not prime.")

#Factorial calculation
def Factorial():
    number = int(input("Enter number: "))
    result = 1
    for i in range(1, number + 1):
        result *= i
    print(result)

#Exit
def Exit():
    print("Exiting...")
    exit() # fully close program.

#Menu
def menu():
    print("0-Exit")
    print("1-Prime number")
    print("2-Factorial")

    choice = input("Choice: ")
    if not choice.isdigit():
        print("Wrong input.")
        return
    switch = {
        "0": Exit,
        "1": Prime,
        "2": Factorial

    }
    if choice in switch:
        switch[choice]()
    else:
        print("Invalid choice.")

while True:
    menu()
    print("\n")
