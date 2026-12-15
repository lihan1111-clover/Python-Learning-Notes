# nested loop = A loop within another loop (outer,inner)
#               outer loop:
#                   inner loop:


for x in range(3): #range(3)--->repeat 3 times
    for y in range(1,10):
       print(y,end="") #same line (end="")
    print() #print new line

#exp1

rows=int(input("Enter the # of rows:"))
columns=int(input("Enter the # of columns:"))
symbols=input("Enter the symbol to use:")

for x in range(rows): 
    for y in range(columns):
       print(symbols,end="") #same line (end="")
    print() #print new line
