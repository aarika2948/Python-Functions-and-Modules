import random
import math
def lucky():
    lucky_no=random.randint(1,100)
    print(f"Your Lucky no. is{lucky_no}")
def random_activity():
    activities=["Read a book", "Go for a walk", "Play chess", "Draw something", "Listen to music", "Cook a new dish"]
    print(f"Your random activity is {random.choice(activities)}")
def guessing():
    secret=random.randint(1,20)
    print("Select a number from 1 to 20.")
    for attempt in range(1, 4):
        guess=int(input("Enter your guess="))
        if guess==secret:
            print("Correct")
            return
        elif guess>secret:
            print("Too high")
        else:
            print("Too low")
    print(f"Out of tries! The number was {secret}")
def math_func():
    num=float(input("Enter a decimal number="))
    print(f"ceil:{math.ceil(num)}")
    print(f"floor:{math.floor(num)}")
    print(f"fabs:{math.fabs(num)}")
    print(f"copysign:{math.copysign(5, num)}")

    a = int(input("Enter first integer for gcd: "))
    b = int(input("Enter second integer for gcd: "))
    print(f"gcd({a}, {b}):", math.gcd(a, b))

def main():
    while True:
        print("\n--- Random Fun Calculator ---")
        print("1. Lucky number")
        print("2. Random activity")
        print("3. Guessing game")
        print("4. Math functions")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            lucky()
        elif choice == "2":
            random_activity()
        elif choice == "3":
            guessing()
        elif choice == "4":
            math_func()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

main()


        