numbers = [12, 5, 8, 21, 30, 7, 14, 3, 18]

def get_even_count(num_list):
    count=0
    for number in num_list:
        if number % 2 == 0:
            count += 1
    return count



def get_odd_total(num_list):
    total=0
    for number in num_list:
        if number % 2 != 0:
            total += number
    return total

def get_max(num_list):
    maximum=max(num_list)
    return maximum


def get_min(num_list):
    minimum=min(num_list)
    return minimum

def get_average(num_list):
    num_greater_than_10 = [number for number in num_list if number > 10]
    average=sum(num_greater_than_10)/len(num_greater_than_10)
    return average



print(f"Total even numbers: {get_even_count(numbers)}")
print(f"Total of odd numbers: {get_odd_total(numbers)}")
print(f"Maximum number: {get_max(numbers)}")
print(f"Minimum number: {get_min(numbers)}")
print(f"Average of numbers greater than 10: {get_average(numbers):.2f}")
