# A function is a block of code that runs only when it is called
# A function is a block of code that is given a name so that you can reuse that code whenever you need it 
# A funtion is used to avoid code repetition

# Creating a function
# We create a function using "def" keyword followed by a function name and parentheses
def my_function():
    print("I am new here")
# NOTE: we dont print a function, we always call a function. We call a function using the function name followed by the parentheses
my_function()

# let say we want to print "welcome to python" 5 times, it is suitable to used a function
# The big idea is: Write the code once, reuse it many times.
def welcome():
    print("Welcome to Python")
welcome()
welcome()
welcome()
welcome()
welcome()

# Function Parameter: A function can also receive information
# def welcome(name): here the "name" is the parameter
def greet(name):
    print("Hello", name)
greet("Muhammed")
greet("Benjamin")
greet("Suhaib")

# A function can have more than one parameter
def add(a, b):
    print(a + b)
add(5, 6)

# PARAMETER VS ARGUMENTS
# Parameter = the name/placeholder inside the function.
# Argument = the actual value you give to the function.


# Return Statement; it is used to send back  value back to the place where the function was called. The function sends the answer back, so you can store or use it.
def sub(a, b):
    return a - b
result = sub(5, 3)
print(result)

def join(hello, name):
    return hello + name
welcome = join("hello ", "muhammed")
print(welcome)

def greet(welcome, name):
    return welcome + name
greetings = greet("Welcome to ", "Pediforte Academy")
print(f"Hi you're {greetings}")
greetings = greet("welcome ", "Benjamin")
print(greetings)

# def person(name, age, gender):
#     name = input("Enter your Name ")
#     age = input("Enter your age ")
#     gender = input("Are a male or female ")
#     print(f"My name is {name}, i am {age} years old, my gender is {gender}")
# person("name", "age", "gender")

# Passing any data type into a function
def my_list(colors):
    for color in colors:
        print(color)
my_colors = ["Red", "Blue", "Green", "Black"]
my_list(my_colors)

def my_dict(person):
    print("Name:", person["name"])
    print("Gender:", person["gender"])
my_person = {
    "name": "Muhammed",
    "gender": "Male"
}
my_dict(my_person)


def my_function():
    return ["Goat", "Dog", "Cat", "Lion", "Parrot"]
animal = my_function()
print(animal[0])
print(animal[1])
print(animal[2])
print(animal[3])
print(animal[4])

def my_function():
    return ("Biro", "Pen", "Book")
education = my_function()
print(education[2])

def my_function():
    return (10, 50)
x, y = my_function()
print(5 + x, 10 + y)

# PASS: Simple means "DO NOTHING FOR NOW"
# Why do we need pass? it is because python doesn't allow you to leave a block completely

# POsitional-Only Argument: it is an argument thta must be passed according to to its position
# You cannot use its parameter name when calling the function
# The "/" symbol is used to create positional-only parameter
def my_function(name, /):
    print("Hello", name)
my_function("Muhammed")

# KEYWORD ONLY PARAMETER
# A keyword-only parameter is a parameter that must be given using its parameter name when you call the function.
# Python uses * to create keyword-only parameters.
# The * basically tells Python: "Everything after me must be passed using a keyword."
def bio_data(name, *, age, country):
    print(f"My name is {name}, i am from {country}, i am {age} years old")
bio_data("Muhammed", age=20, country="Nigeria")

# python args is used to accept any number of positional arguments
def my_function(*args):
    print(args)
my_function(10,20,30,40,50)

def fruits(*args):
    for fruit in args:
        print(fruit)
fruits("Pineapple", "Mango", "Pear", "Watermelon")


def add_numbers(*args):
    total = 0
    for number in args:
        total += number
    return total

print(add_numbers(2, 4, 6, 8))


# **kwargs allows a function to accept any number of keyword arguments.
def student(**kwargs):
    print(kwargs)
student(name="Muhammed", age=20, country="Nigeria")

# You can loop through it
def student(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)
student(name="Muhammed", age=20, country="Nigeria")


def my_function(username, **person):
    print("Username:", username)
    print("Additional Details")
    for key, value in person.items():
        print(key + ":", value)
my_function("Muhammed", age = 20, hobby = "Playing Football")

# Combining args and kwargs together
def person(age, *name, **kwargs):
    print(name, age)
    print(kwargs)
person("Muhammed", 20,  Country="Nigeria", Department="Computer Science")

# we can loop through it
def my_function(*args, **kwargs):
    print("positional argument:")
    for value in args:
        print(value)
    print("Keyword argument:")
    for key, value in kwargs.items():
        print(key, ":", value)

# name = input("Enter your name: ")
# age = int(input("Enter your age: "))
# gender = input("Enter your gender: ")
# country = input("Enter your country: ")
# dept = input("Enter your department: ")
my_function("Muhammed", 20, "Male", Country="Nigeria", Dept="Computer Science")

# Unpacking with list using *
def add(a, b, c):
    print(a + b + c)
numbers = [30, 50, 70]
add(*numbers)

def student(name, age):
    print(name)
    print(age)
student_inf0 = ("Muhammed", 20)
student(*student_inf0)

def fruits(name, color):
    print(name, ":", color)
fruits_info = [
    {
        "name": "Watermelon",
        "color": "Green" 
    },
    {
        "name": "Orange",
        "color": "Orange"
    },
    {
        "name": "Apple",
        "color": "Red"
    }

]
for fruit_dict in fruits_info:
    fruits(**fruit_dict)