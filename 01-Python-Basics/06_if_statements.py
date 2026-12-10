# if = Do some code only IF some condition is True
#      Else do something else

#Example 1

age=int(input("Enter your age :"))

if age >=100 :
    print("You are too old to sign up")
elif age>= 18:
    print("You are now sign up!")
elif age<0:
    print("You haven't been born yet!")
else:
    print("You must be 18+ to sign up")

#You can put a lot of elif,It's like conditions between if and else
#if and else only once

#Example 2
response=input("Would you like food? (Y/N): ")
if response=="Y":
    print("Have some food!")
#comparison---->use double = (==) "when have options"
else:
    print("No food for you!")

#Example 3

name=input("Enter your name: ")

if name=="":
    print("You did not type in your name! ")
else:
    print(f"Hello {name}!")

#Example 4
#Use boolean to show,either true or false
#In here : True---->if
#          False--->else
for_sale=False

if for_sale:
    print("This item is for sale")
else:
    print("This item is NOT for sale")
