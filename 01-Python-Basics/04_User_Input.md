# User Input

## 1. Concept

- A function that prompts the user to enter data
- Return data as a *string* (even when you type in number)

### Basic Example :
- combining with f string
```python
name=input("What is your name?:")
print(f"Hello {name}")
```

## Output :
```python
What is your name?: ________
Hello ________
```
## 2.Application

### A. User Input with Type Casting
---
If we want to perform mathematical calculations using user input, we need Type Casting.

- **Because input always return data as a string,so we need to change it to integer or float**
- Otherwise,we cannot perform calculation.

### Example :
```python
age=int(input("How old are you?:"))
age=age+1
print(f"Next year,You are {age} years old")
```

### Output :
```python
How old are you?:_______
Next year,you are _______ years old.
```
## 3.My Understanding
- Input is like a receiver,allow user to type something with given clue or prompt.Then with `print()`,We can present it on the screen
- 
