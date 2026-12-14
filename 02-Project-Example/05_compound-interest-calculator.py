#Python compound interest calculator
#first stage,,cannot calculate when =0
principle = 0
rate= 0
time= 0

while principle <=0:
    principle = float(input("Enter the principle amount: "))
    if principle <=0:
        print("principle can't be less than or equal to zero")

while rate <=0:
    rate = float(input("Enter the interest rate: "))
    if rate <=0:
        print("Interest rate can't be less than or equal to zero")

while time <=0:
    time = int(input("Enter the time in years: "))
    if time <=0:
        print("Time can't be less than or equal to zero")

total=principle*pow(1+rate/100,time)
print(f"Balance after {time} year/s: ${total:.2f}")





#Python compound interest calculator
#second stage : while True :..... else:break
#while True--->condition always True ,python keep execute the loop
#break ---> stop the loop

principle = 0
rate= 0
time= 0

while True:
    principle = float(input("Enter the principle amount: "))
    if principle <0:
        print("principle can't be less than zero")
    else:
        break
while True:
    rate = float(input("Enter the interest rate: "))
    if rate <0:
        print("Interest rate can't be less than zero")
    else:
        break

while True:
    time = int(input("Enter the time in years: "))
    if time <0:
        print("Time can't be less than zero")
    else:
        break
total=principle*pow(1+rate/100,time)
print(f"Balance after {time} year/s: ${total:.2f}")
