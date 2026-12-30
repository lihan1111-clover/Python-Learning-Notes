numbers = [12, 5, 8, 21, 30, 7, 14, 3, 18]


num_greater_than_10=[number for number in numbers if number > 10]
print(f"Numbers greater than 10: {num_greater_than_10}")


even_number = 0
for number in numbers:
    if number % 2 == 0:
        even_number+=1
print(f"\nTotal even number: {even_number}")

odd_number = 0
for number in numbers:
    if number % 2 != 0:
        odd_number+=number
print(f"\nTotal of odd number: {odd_number}")

print(f"\nMaximum number: {max(numbers)}")
print(f"Minimum number: {min(numbers)}")


average=sum(num_greater_than_10)/len(num_greater_than_10)
print(f"\nAverage of numbers greater than 10: {average:.2f}")
