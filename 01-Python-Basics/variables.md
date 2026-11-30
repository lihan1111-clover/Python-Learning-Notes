# Python Variables

## 1. Definition

A variable is a container used to store data.

It allows us to save information and use it later in our program.

## 2. Basic Syntax

There are **4** types of variables :

1.string

2.integer

3.float

4.Boolean

## 3. Examples

**String**

```python
name="Lihan"
```

**Integer**

```python
age=18
height=180
weight=70
```

**Float**

```python
price=7.99
```

**Boolean**

```python
is_raining=True
if is_raining:
print("It is rainy")
else:
print("It is sunny")
```

## 4. Small Notes

In the example above:

**You May Notice:**

- For *String* ,you need to included **" "**

- For *Integer* and *Float*,you dont need to add anything,just numbers

- For *Boolean*,It is either **True** or **False**,Combining with *if* , *else* , *elif*

- When you print it make sure do like this : `print("I am lihan")`, **" "** will show the thing you want to present on screen.

## 5.Special Case

**What if you wanna print something together with variables? :**

- *Here is it :*

- You need to use **f string**,together with variables **{ }**

```python
print(f"My name is {name}")
```

## 6. Common Mistakes

Incorrect:

```python
2name = "Alex"
```

Correct:

```python
name2 = "Alex"
```

A variable name cannot start with a number.

## 8. My Understanding

A variable is like a box that stores information.

I can give the box a name and use that name to access the information later.
