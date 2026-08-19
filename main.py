my_first_name = "Ade"
my_last_name = "Bola"
my_age = 20
print(f"My first name is {my_first_name} and my last name is {my_last_name} and i am {my_age} years old")
print(type(my_age))

x = 5
y = 3.14
z = "hello"
color = ["Red", "Blue", "Green", "Purple"]
car = ("Volvo", "BMW", "Benz")
bio_data = {"name": "Muhammed", " age": "20"}
fruits = {"apple", "mango", "pineapple"}
p = bool(6)
print(type(x))
print(type(y))
print(type(z))
print(type(color))
print(type(car))
print(type(bio_data))
print(type(fruits))
print(type(p))


# Arithmetic Operator (they are used in numeric vaue to perform mathematical operations)
x = 19
y = 10
print(x + y)
print(x - y)
print(x / y)
print(x % y)
print(x // y)
print(y ** x)
print(x * y)

# Assignment operator (they are used to assign values to a variable)
p = 10
p += 5
print(p)
p = 10
p -= 10
print(p)
q = 20
q &= 10
print(q)
k = 5
k >>= 2
print(k)

# ternary operator
fruit = "mango"
color = "green"
mango= "bad" if color == "deep yellow" else "good"
print(mango)

weather = "sunny"
rain = "fall" if weather == "rain" else "it didn't rain"
print(rain)

num = 11
y = "even" if num % 2 == 0 else "odd"
print(y)

m = 6
n = 9
print(n == m)
print(m != n)
print(m > n)
print(m < n)
print(m >= n)
print(m <= n)

# Logical Operator
x = 10
print(x < 15 and x > 8)
print(x > 2 or x > 20)
print(not(x > 3 and x < 20))

# Code Challlenge
a = 15
b = 4
print(a % b)
print(a // b)
print(a ** b)
a += 10
print(a)