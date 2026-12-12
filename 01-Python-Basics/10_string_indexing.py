# indexing = accessing elements of a sequence using [] (indexing operators)
#            [start : end : step]


credit_number="1234-5678-9012-3456"

#print credit_number at index of 0
print(credit_number[0])

#print first 4 digits
#starting index is inclusive 有算
#ending index is exclusive 没有算
print(credit_number[0:4])

#print all index after index 5
print(credit_number[5:])

#print index number count from behind ---> using negative sign
print(credit_number[-1])
print(credit_number[-2])

#step--->count by how much

#print every index with step of 2
print(credit_number[::2])

#reverse the string
print(credit_number[::-1])

#exercise
last_digit=credit_number[-4:]
print(f"XXXX-XXXX-XXXX-{last_digit}")
