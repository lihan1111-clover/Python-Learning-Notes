#exercise 1:Movie Ticket System
name=input("Enter your name: ")
age=int(input("Enter your age: "))
is_member=input("Are you a Premium member? (Yes/No): ")


if age<0:
    print("Invalid age")
else:
    if age<12:
        ticket_price=8
    elif 12<=age<=17:
        ticket_price=12
    elif 18<=age<=59:
        ticket_price=18
    else:
        ticket_price=10

    if is_member=="Yes":
        discount=ticket_price*0.2
    elif is_member=="No":
        discount=0
    else:
        discount = None
        print("Invalid membership status")

    if discount is not None:
        final_price = ticket_price - discount
        print("====MOVIE TICKET====")
        print(f"Name: {name}")
        print(f"Age: {age}")
        print(f"Original Price: {ticket_price:.2f}")
        print(f"Discount: {discount:.2f}")
        print(f"Final Price: {final_price:.2f}")
        print("====================")
        
        #总之就是要对齐 align ，python很看重这个
        #脑子不要死死 要灵活一点，不要被限制
