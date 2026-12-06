while True:
    try:
        bill=float(input("Enter the total amount="))
        discount=float(input("Enter the discount="))
        people=int(input("Enter the number of people="))
        amount=(bill-(bill*discount/100))
        share=(amount/people)
    except ValueError:
        print("Only numbers can be entered.")
    except ZeroDivisionError:
        print("The number of people cant be 0.")
    else:
        print(f"Each person with pay {round(share, 2)}.")
        break
    finally:
        print("This is the final bill breakup.")
