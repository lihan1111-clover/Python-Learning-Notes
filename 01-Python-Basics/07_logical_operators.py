#logical operators = evaluate multiple conversion (or,and,not)
#                    or  = at least one condition must be True
#                    and = both conditions must be True
#                    not = inverts the condition (not False, not True)

#similar as SCO15 matrik : Logic gate

#or

temp = 20
is_raining= True

if temp>35 or temp <0 or is_raining:
    print("The outdooor event is cancelled")
else:
    print("The outdoor event is still scheduled")

#combination
#and

temp=20
is_sunny=False

if temp >=28 and is_sunny:
    print("It is HOT outside 🥵")
    print("It is SUNNY ☀️")
elif temp<=0 and is_sunny:
    print("It is COLD outside 🥶")
    print("It is SUNNY ☀️")
elif 28 > temp > 0 and is_sunny:
    print("It is WARM outside 😊")
    print("It is SUNNY ☀️")

#not

if temp >=28 and not is_sunny:
    print("It is HOT outside 🥵")
    print("It is CLOUDY ☁️")
elif temp<=0 and not is_sunny:
    print("It is COLD outside 🥶")
    print("It is CLOUDY ☁️")
elif 28 > temp > 0 and not is_sunny:
    print("It is WARM outside 😊")
    print("It is CLOUDY ☁️")
