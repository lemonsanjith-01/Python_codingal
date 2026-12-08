valid = False
while not valid:
    try:
        input_bill = float(input("Enter the bill amount: "))
        input_discount = float(input("Enter the discount percent: "))
        input_people = int(input("Enter the number of people: "))
        discount_amount = input_bill * (input_discount / 100)
        final_bill = input_bill - discount_amount
        amount_per_person = final_bill / input_people
    except ValueError:
        print("Please type numbers only.")
    except ZeroDivisionError:
        print("The number of people cannot be 0.")
    else:
        print(f"Final bill: ${final_bill:.2f}")
        print(f"Amount per person: ${amount_per_person:.2f}")
        valid = True
    finally:
        print("Attempt finished.")
