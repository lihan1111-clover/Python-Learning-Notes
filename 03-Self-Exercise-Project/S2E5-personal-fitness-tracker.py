#personal fitness tracker
total_time=[]
days_exercised=0


name = input("Enter your name: ")
for day in range(1,8):
    time = int(input(f"Day {day} (minutes): "))
    while time < 0:
        print("You have to enter a valid time")
        time = int(input(f"Day {day}: "))
    total_time.append(time)
for time in total_time:
    if time > 0:
        days_exercised += 1

print("======= FITNESS REPORT ======")
print(f"\nName: {name}")
for day,time in enumerate(total_time,start=1):
    print(f"Day {day}: {time} minutes")
print(f"\nTotal Workout: {sum(total_time)}")
print(f"Daily Average: {sum(total_time)/7:.2f}")
print(f"Highest: {max(total_time)}")
print(f"Lowest: {min(total_time)}")
print(f"Days Exercised: {days_exercised}")
