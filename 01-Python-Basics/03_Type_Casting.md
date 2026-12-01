# Type Casting

## 1. Concept

### Type Casting is the process of converting a variable from one data type to another.
For example:

- Integer (int) → Float (float)

- Float (float) → Integer (int)

- String (str) → Integer (int)

## 2. Common Type Casting Functions

| Function | Description | Example |
|---|---|---|
| str() | Converts to string | str(100) → "100"|
| int() | Converts to integer | int(3.9) → 3 |
| float() | Converts to float | float(5) → 5.0 |
| bool() | Converts to boolean | bool(1) → True|
---
### A.str()

Converts a value into a string.
```python
age = 18
age = str(age)

print(type(age))
```
Output :
```python
<class 'str'>
```
---
### B.int()

Converts a value into an integer.
```python
x = 5.9
y = int(x)

print(y)
```
Output :
```python
5
```
**Note: int() removes the decimal part. It does NOT round the number.**

---
### C.float()
Converts a value into a floating-point number.
```python
x = 10
y = float(x)

print(y)
```
Output:
```python
10.0
```
---

### D. bool()
Converts a value into a Boolean (True or False).
```python
rint(bool(1))       # True
print(bool(0))       # False
print(bool("Hello")) # True
print(bool(""))      # False
```

Note:
- 0 is False.
- Empty strings ("") are False.
- Most other values are True.

## 3. Type Casting with User Input

This is especially important when using input().

**Remember: input() always returns a string (str), even when the user enters a number.**

Example:
```python
age = input("Enter your age: ")
print(type(age))
```

Output :
```python
<class 'str'>
```

**To perform mathematical calculations, we need to convert the input.**

*Correct Example:*
---
```python
age = int(input("Enter your age: "))
print(age + 1)
```

If the user enter 18 :

Output :
```python
19
```

Explanation:
- input() receives the user's input as a string.
- int() converts the string into an integer.
- Python can now perform mathematical calculations.

## 4.Common Mistakes

### Mistake 1: Adding a string and an integer
```python
age = input("Enter your age: ")
print(age + 5)
```
- This causes a TypeError because Python cannot directly add a string and an integer.

Solution:
```python
age = int(input("Enter your age: "))
print(age + 5)
```

### Mistake 2: Converting an invalid string into an integer
```python
x = int("Hello")
```
- This causes a ValueError because "Hello" is not a valid integer representation.
- Remember: Not every string can be converted into an integer or float.

## 5. Important Notes

| Concept | Meaning |
|---|---|
| type() | identify data types |
| int() | Convert to integer |
|float() | Convert to float |
|str() | Convert to string |
|bool() | Convert to Boolean |
| Implicit Casting | Python converts automatically |
| Explicit Casting | Programmer converts manually |
| input() | Always returns a string |

## 6. My Understanding

Typecasting is a function for changing/switching the data types.

Frequently using in `input()`



