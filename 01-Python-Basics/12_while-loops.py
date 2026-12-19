# while loop = execute some code WHILE some condition remains true
# while True: ---> continuously execute code
#exp1
name=input("Enter your name: ")

#continue prompting user to type in their name
#while name=="" remains true , execute following code
#               until the code is no longer true
while name=="":
    print("You did not enter your name")
    name = input("Enter your name: ")
print(f"Hello {name}")



#exp2
age=int(input("Enter your age: "))

while age<0:
    print("Age can't be negative")
    age=int(input("Enter your age: "))

print(f"You are {age} years old")



#exp3

food=input("Enter a food you like (q to quit):")

#if didn't type "q" to quit,it will keep asking until infinity
while not food =="q":
    print(f"You like {food}")
    food=input("Enter another food you like (q to quit):")

print("bye")



#exp4

num=int(input("Enter a number between 1 - 10: "))

while num<1 or num >10:
    print(f"{num} is not valid")
    num = int(input("Enter a number between 1 - 10: "))

print(f"Your number is {num}")
