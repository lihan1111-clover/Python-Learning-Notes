#exercise 2 Electric Bill Calculator

name=input("Enter your name: ")
electrical_usage=int(input("Enter electrical usage (kWh): "))

if electrical_usage<0:
    print("Invalid Usage")
else:
    if 0<=electrical_usage<=100:
        bill=electrical_usage*0.5
    elif 100<electrical_usage<=200:
        bill=50+((electrical_usage-100)*0.75)
    elif 200<electrical_usage<=300:
        bill=125+((electrical_usage-200)*1)
    else:
        bill=225+((electrical_usage-300)*1.2)

    print("====ELECTRICAL BILL====")
    print(f"Name: {name}")
    print(f"Electrical usage: {electrical_usage}")
    print(f"Total Bill: RM {bill:.2f}")
    print("========================")
