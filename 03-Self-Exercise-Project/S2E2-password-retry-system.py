#password retry system

correct_password="python123"
attempts=0


while True:
    password=input("Enter password: ")
    attempts+=1
    if password == correct_password:
        print("Login Successful!")
        break
    elif attempts == 3:
        print("Account Locked!")
        break
    else:
        print("Incorrect Password.Try again.")
        print(f"You have {3-attempts} attempts remaining.")
