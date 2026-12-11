# conditional expression = A one-line shortcut for the if-else statement (ternary operator)
#                          Print or assign one of two values based on a condition
# formala               = X if condition else Y

num =5
a=6
b=7
age=25
temperature=30
user_role="admin"

print("Positive" if num >0 else "Negative")

#exp1
result="EVEN" if num%2==0 else "ODD"
print(result)

#exp2
max_num=a if a>b else b
print(max_num)

#exp3
min_num=a if a<b else b
print(min_num)

#exp4
status="Adult" if age >=18 else "Child"
print(status)

#exp5
weather="HOT" if temperature> 20 else "COLD"
print(weather)

#exp6
access_level="Full Access" if user_role =="admin" else "Limited access"
print(access_level)
