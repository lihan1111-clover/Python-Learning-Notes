#Project : Personal Event Budget Planner
event_name=input("Enter Event Name: ").strip()
total_budget=float(input("Enter Total Budget: "))
food_drink_cost=float(input("Enter Food and Drink Cost: "))
decoration_cost=float(input("Enter Decoration Cost: "))
venue_cost=float(input("Enter Venue Cost: "))
entertainment_cost=float(input("Enter Entertainment Cost: "))
other=float(input("Enter Other Expenses: "))

if total_budget<=0  :
    print("Invalid Total Budget")
elif food_drink_cost<0:
    print("Invalid Food & Drink Cost")
elif decoration_cost<0:
    print("Invalid Decoration Cost")
elif venue_cost<0:
    print("Invalid Venue Cost")
elif entertainment_cost<0:
    print("Invalid Entertainment Cost")
elif other<0:
    print("Invalid Other Expenses")
else:
    total_expenses=food_drink_cost+decoration_cost+venue_cost+entertainment_cost+other
    remaining_budget=total_budget-total_expenses
    budget_usage=(total_expenses/total_budget)*100

    if total_expenses < total_budget:
        status="Within Budget"
    elif total_expenses == total_budget:
        status="Budget Fully Used"
    else:
        status="Over Budget"

    print("\n==== EVENT BUDGET REPORT ====")

    print(f"\nEvent Name: {event_name}")

    print(f"\nTotal Budget: {total_budget:.2f}")

    print("\n---- EXPENSES ----")
    print(f"Food & Drink Cost: {food_drink_cost:.2f}")
    print(f"Decorations: {decoration_cost:.2f}")
    print(f"Venue: {venue_cost:.2f}")
    print(f"Entertainment: {entertainment_cost:.2f}")
    print(f"Other Expenses: {other:.2f}")

    print("\n---- SUMMARY ----")
    print(f"Total Expenses: {total_expenses:.2f}")
    print(f"Remaining Budget: {remaining_budget:.2f}")
    print(f"Budget Usage: {budget_usage:.2f}%")

    print(f"\nStatus: {status}")
    print("\n==============================")

    if budget_usage>80:
        print("\nWarning:You are approaching your budget limit!")
    else:
        print("\nYour budget is in reasonable range!")

    if max(food_drink_cost,decoration_cost,venue_cost,entertainment_cost,other)> 0.5*total_budget:
        print("\nWarning:High Expenses")
    else:
        print("\nYour expenses are in reasonable range!")
