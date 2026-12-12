#exercise 3 Scholarship Eligibility Checker

name=input("Enter your name: ")
academic_score=int(input("Enter academic score: "))
monthly_family_income=int(input("Enter monthly family income: "))

if academic_score<0 or academic_score>100:
    print("Invalid Academic Score")
elif monthly_family_income<0 :
    print("Invalid Family Income")
else:
    if academic_score>=85 and monthly_family_income<5000:
        result="Eligible"
    else:
        result="Not Eligible"

    print("====SCHOLARSHIP RESULT====")
    print(f"Name: {name}")
    print(f"Academic score: {academic_score}")
    print(f"Monthly family income: RM{monthly_family_income:.2f}")
    print(f"Status: {result}")
    print("==========================")
