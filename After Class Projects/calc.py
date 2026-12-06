def add(a, b):
    print(f"The sum of {a} and {b} is {a + b}.")

def sub(a, b):
    print(f"The difference of {a} and {b} is {a - b}.")

def pro(a, b):
    print(f"The product of {a} and {b} is {a * b}.")

def div(a, b):
    print(f"The quotient when {a} is divided by {b} is {a / b}.")

def power(a, b):
    print(f"{a} raised to the power {b} is {a ** b}.")

while True:
    try:
        a = float(input("Enter the first number = "))
        b = float(input("Enter the second number = "))
        print("The available operations are:\n 1) Addition\n 2) Subtraction\n 3) Multiplication\n 4) Division\n 5) Exponentiation\n")
        op = int(input("Enter an operation number = "))

        if op == 1:
            add(a, b)
        elif op == 2:
            sub(a, b)
        elif op == 3:
            pro(a, b)
        elif op == 4:
            div(a, b)
        elif op == 5:
            power(a, b)
        else:
            print("Not a valid number.")
            continue

        print("Your calculation is complete.")
        break

    except ValueError:
        print("Only numbers are accepted.")
    except ZeroDivisionError:
        print("A number can't be divided by zero.")