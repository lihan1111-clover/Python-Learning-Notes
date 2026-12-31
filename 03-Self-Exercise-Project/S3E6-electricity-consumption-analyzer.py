#electricity consumption analyzer

electricity_data = {
    "Monday": 12.5,
    "Tuesday": 15.0,
    "Wednesday": 10.5,
    "Thursday": 18.0,
    "Friday": 20.5,
    "Saturday": 16.0,
    "Sunday": 14.5
}

def get_total_consumption(data):
    total=sum(data.values())
    return total

def get_average_consumption(data):
    average=sum(data.values())/len(data)
    return average

def get_high_consumption_days(data,threshold=17.0):
    high_consumption=[]
    for days,electricity_used in data.items():
        if electricity_used > threshold:
            high_consumption.append((days,electricity_used))
    return high_consumption

def get_highest_consumption_day(data):
    highest_consumption=0
    highest_consumption_day=""
    for days,electricity_used in data.items():
        if electricity_used > highest_consumption:
            highest_consumption=electricity_used
            highest_consumption_day=days
    return highest_consumption_day,highest_consumption



print(f"Total Consumption: {get_total_consumption(electricity_data)} kWh")
print(f"Average Consumption: {get_average_consumption(electricity_data):.2f} kWh")
print("\nHigh Consumption Days:")
for which_day,amount_electricity in get_high_consumption_days(electricity_data):
    print(f"{which_day} - {amount_electricity:.2f} kWh")

day,consumption=get_highest_consumption_day(electricity_data)
print(f"\nHighest Consumption: {day} - {consumption:.2f} kWh")
