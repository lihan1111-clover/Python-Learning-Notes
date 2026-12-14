# for loops = execute a block of code a fixed number of times.
#             You can iterate over a range,string,sequence,etc.

#print 1-10
for x in range(1,11):
    print(x)


#print reverse 1-10 (step2)    
for x in reversed(range(1,11,2)):
    print(x)


#exp3
credit_card="1234-5678-9012-3456"

for x in credit_card:
    print(x)

#continue---> skip
for x in range(1,21):
    if x==13 :
        continue
    else:
        print(x)

#skip odd number
for i in range (1,11):
    if not i % 2:
        continue
    else:
        print(i)
