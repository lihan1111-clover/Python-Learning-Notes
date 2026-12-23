# function = A block of reusable code
#            place () after the function name to invoke(compute) it

def happy_birthday():
    print("Happy Birthday to you!")
    print("You are old!")
    print("Happy Birthday to you!")
    print()

#print 3 times
happy_birthday()
happy_birthday()
happy_birthday()


#can insert variable
#order is matters,do not mix it
def happy_birthday(name,age):
    print(f"Happy Birthday to {name}!")
    print(f"You are {age} years old!")
    print("Happy Birthday to you!")
    print()

happy_birthday("Bro",20)
happy_birthday("Steve",30)
happy_birthday("Joe",40)


#exp1
def display_invoice(username,amount,due_date):
    print(f"Hello {username}")
    print(f"Your bill of ${amount:.2f} is due: {due_date}")

display_invoice("BroCode",42.50,"01/01")


# return = statement used to end a function
#          and sent a result back to the caller

#return something back with a function

#exp1
def add(x,y):
    z = x+y
    return z

def subtract(x,y):
    z = x-y
    return z

def multiply(x,y):
    z = x*y
    return z

def divide(x,y):
    z = x/y
    return z

print(add(1,2))
print(subtract(1,2))
print(multiply(1,2))
print(divide(1,2))

#exp2
def create_name(first,last):
    first = first.capitalize()
    last = last.capitalize()
    return first+ " " +last

full_name = create_name("spongebob","squarepants")
print(full_name)
