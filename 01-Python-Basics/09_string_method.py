#string method

#small notes:
#len()--->find the length,including space
#.find()--->find the first occurrence of given character
#.rfind()--->find the last occurrence of given character
#.capitalize--->capitalize first character
#.upper()--->make all characters upper case
#.lower()--->make all characters lower case
#.isdigit()--->Is the string contains only digits(True/False)
#.isalpha()--->Is the string contains only characters?(True/False)
#.count()--->count how many "characters" within the string,return integer
#.replace("x","y")---->replace x with y

#contains various string method
print(help(str))




#exp1
name=input("Enter your full name: ")

#len()--->find the length,including space
result=len(name)
print(result)



#exp2

name=input("Enter your full name:")

#.find()--->find the first occurrence of given character
#.rfind()--->find the last occurrence of given character
# count from 0 as first
#if cannot find,will return -1
result=name.find(" ")
ass=name.rfind(" ")

print(result)
print(ass)



#exp3
name=input("Enter your full name: ")

#.capitalize--->capitalize first character
name=name.capitalize()
print(name)



#exp3
name=input("Enter your full name: ")

#.upper()--->make all characters upper case
#.lower()--->make all characters lower case
name=name.upper()
print(name)



#exp4

name=input("Enter your full name: ")

#.isdigit()--->Is the string contains only digits(True/False)
#only digits!
#combine characters and digit is False
result=name.isdigit()

#.isalpha()--->Is the string contains only characters?(True/False)
ass=name.isalpha()

print(result)
print(ass)


#exp5
phone_number=input("Enter your phone number #: ")

#.count()--->count how many "characters" within the string,return integer
result= phone_number.count("-")
#.replace("x","y")---->replace x with y
ass=phone_number.replace("-"," ")

print(result)
print(ass)

#validate user input exercise
# 1. username is no more than 12 characters
# 2. username must not contain spaces
# 3. username must not contain digits



username=input("Enter a username: ")

if len(username) > 12:
    print("Your usernam cannot be more than 12 characters")
elif not username.find(" ") ==-1:
    print("Your username can't contain spaces")
elif not username.isalpha():
    print("Your username can't contain numbers")
else:
    print(f"Welcome {username}")





