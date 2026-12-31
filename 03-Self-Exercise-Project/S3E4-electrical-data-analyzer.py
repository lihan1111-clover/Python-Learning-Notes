#electrical data analyzer

currents = [0.12, 0.15, 0.18, 0.22, 0.25, 0.30, 0.35, 0.40]


def get_average(current_list):
    average = sum(current_list) / len(current_list)
    return average

def get_highest(current_list):
    highest = float(max(current_list))
    return highest

def get_lowest(current_list):
    lowest = float(min(current_list))
    return lowest


def get_above_threshold(current_list,threshold=0.20):
    current_greater_threshold=[]
    for current in current_list:
        if current > threshold:
            current_greater_threshold.append(current)
    return current_greater_threshold

print(f"Average Current: {get_average(currents):.2f} A")
print(f"Highest Current: {get_highest(currents):.2f} A")
print(f"lowest Current: {get_lowest(currents):.2f} A")
print(f"Currents above 0.20 A: {get_above_threshold(currents)}")
