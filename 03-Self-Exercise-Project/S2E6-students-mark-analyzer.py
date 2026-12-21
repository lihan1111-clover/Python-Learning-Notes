#students mark analyzer
students = {
    "Alex": 85,
    "Ben": 72,
    "Cindy": 93,
    "David": 48,
    "Emily": 67
}

total=0
num_of_students=0

for key, value in students.items():
    print(f"{key}: {value}")
    if value >= 50:
        print("Pass")
    else:
        print("Fail")
    print()

    total=total+value
    num_of_students=num_of_students+1

average=total/num_of_students

print(f"Average Marks: {average}")
