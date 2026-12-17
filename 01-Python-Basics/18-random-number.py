import random

#method
print(help(random))

#print random number (integer)
#(a,b)--->range from a to b
number =random.randint(1,6)
print(number)

#set like this also can
low=1
high=100
number = random.randint(low,high)
print(number)

#random--->random floating number
number = random.random()
print(number)

#choice--->pick random choice from sequence
options=("rock", "paper", "scissors")
option =random.choice(options)
print(option)

#shuffle--->pick random from list
cards=["2","3","4","5","6","7","8","9","10","J","Q","K","A"]
random.shuffle(cards)
print(cards)
