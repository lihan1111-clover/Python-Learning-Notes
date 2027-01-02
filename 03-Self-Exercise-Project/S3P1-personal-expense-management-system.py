#personal-expense-management-system

expense_data = {
    "Monday": {
        "Food": 15.50,
        "Transport": 5.00,
        "Entertainment": 20.00
    },
    "Tuesday": {
        "Food": 12.00,
        "Transport": 4.00,
        "Shopping": 35.00
    },
    "Wednesday": {
        "Food": 18.00,
        "Transport": 5.00,
        "Entertainment": 10.00
    },
    "Thursday": {
        "Food": 14.00,
        "Transport": 6.00,
        "Shopping": 50.00
    },
    "Friday": {
        "Food": 25.00,
        "Transport": 5.00,
        "Entertainment": 30.00
    },
    "Saturday": {
        "Food": 35.00,
        "Transport": 8.00,
        "Shopping": 80.00
    },
    "Sunday": {
        "Food": 20.00,
        "Transport": 5.00,
        "Entertainment": 15.00
    }
}

#1
def get_total_expense(data):
    total = 0
    for day, expenses in data.items():
        for category, expense in expenses.items():
            total += expense
    return total

print(f"Total Expense: RM {get_total_expense(expense_data):.2f}")

#2
def get_average_expense(data):
    average=get_total_expense(data)/len(data)
    return average

print(f"Average Expense: RM {get_average_expense(expense_data):.2f}")

#3

def get_category_expense(data):
    expense_list = {}
    for day, expenses in data.items():
        for category, expense in expenses.items():
            expense_list[category] = expense_list.get(category, 0) + expense
    return expense_list

print("\nCategory Expenses:")

category_expense = get_category_expense(expense_data)
for total_category,total_expense in category_expense.items():
    print(f"{total_category}: {total_expense:.2f}")

#4

def get_highest_expense(data):
    highest_expense = 0
    highest_day=""
    highest_category=""
    for day, expenses in data.items():
        for category, expense in expenses.items():
            if expense > highest_expense:
                highest_expense = expense
                highest_day = day
                highest_category = category

    return highest_day, highest_category,highest_expense

print("\nHighest Expense:")
high_day, high_category, high_amount = get_highest_expense(expense_data)
print(f"{high_day} - {high_category} - RM{high_amount:.2f}")
#5

def get_over_budget_days(data,budget=60):
    over_budget_list = []
    for day, expenses in data.items():
        daily_total = sum(expenses.values())

        if daily_total > budget:
            over_budget_list.append((day, daily_total))
    return over_budget_list
print("\nOver budget Days:")
for what_day,amount in get_over_budget_days(expense_data):
    print(f"{what_day} - RM{amount:.2f}")

#6

def get_daily_summary(data):
    daily_summary = {}

    for day, expenses in data.items():
        total = sum(expenses.values())
        transaction=len(expenses)
        average = total/transaction
        daily_summary[day]={
            "total":total,
            "transaction":transaction,
            "average":average,
        }
    return daily_summary
print("\nDaily Summary:")
print(get_daily_summary(expense_data))

daily_sum = get_daily_summary(expense_data)
for which_day,stats in daily_sum.items():
    print(f"\n{which_day}:"
          f"\ntotal: RM{stats['total']}"
          f"\ntransaction: {stats['transaction']} "
          f"\naverage: RM{stats['average']:.2f}")
