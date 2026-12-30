#word analyzer

sentence = "Python is fun and Python is powerful"

def total_characters():
    return len(sentence)
print(f"Total Characters: {total_characters()}")

def total_words():
    return len(sentence.split())
print(f"Total Words: {total_words()}")

print("\nWords:")
for word in sentence.split():
    print(word)


letter_o = 0
for letter in sentence:
    if letter =="o":
        letter_o+=1
print(f"\nThe letter 'o' appears {letter_o} times.")
