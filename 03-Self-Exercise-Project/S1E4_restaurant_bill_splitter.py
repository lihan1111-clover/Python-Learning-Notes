#Restaurant Bill Splitter
name=input("Enter your name: ")
bill_amount=float(input("Enter your bill amount: "))
no_of_people=int(input("Enter number of people: "))
tip_percentage=float(input("Enter tip percentage: "))

if bill_amount <0:
    print("Invalid Bill Amount")
elif no_of_people <= 0:
    print("Invalid Number of People")
elif tip_percentage < 0:
    print("Invalid Tip Percentage")
else:
    tip=bill_amount*(tip_percentage/100)
    total_bill=bill_amount+tip
    per_person=total_bill/no_of_people

    print("====RESTAURANT BILL====")
    print(f"Name: {name}")
    print(f"Original Bill: {bill_amount:.2f}")
    print(f"Tip Amount: {tip:.2f}")
    print(f"Total Bill: {total_bill:.2f}")
    print(f"Number of people: {no_of_people}")
    print(f"Amount Per Person: {per_person:.2f}")
    print("========================")
