#sensor data analyzer
temperature_data = {
    "09:00": 25.5,
    "10:00": 27.0,
    "11:00": 29.5,
    "12:00": 31.0,
    "13:00": 30.0,
    "14:00": 28.5
}


def get_average_temperature(data):
    average=sum(data.values()) / len(data)
    return average

def get_highest_temperature(data):
    highest=max(data.values())
    return highest

def get_hot_periods(data,threshold=29.0):
    hot_periods=[]

    for time,temperature in data.items():
        if temperature > threshold:
            hot_periods.append((time,temperature))
    return hot_periods


print(f"Average Temperature: {get_average_temperature(temperature_data):.2f}°C")
print(f"Highest Temperature: {get_highest_temperature(temperature_data)}°C")
print("\nHot Periods:")
for period,temperature_ in get_hot_periods(temperature_data):
    print(f"{period} - {temperature_}°C")
