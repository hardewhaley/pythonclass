# SCOPE: It is an area of a program where variable is vsisible and accesible
# Local Scope: Local scope is the area inside a function where a variable is visible and accessible
def my_function():
    x = 6
    print(x)
my_function()

# Global Scope: it is an area outside a function where a variable is visible and accesible
x = 10
def number():
    print(x)
number()

# We can also use the global keyword to create a global variable if youre stuck in the local scope
# The global keyword allows you to modify a global variable from inside a function.
x = 15
def myfunc():
    global x
    x = 20
myfunc()
print(x)


# The LEGB Rule: LEGB is the order Python follows when it is trying to find a variable.
# L → Local
# E → Enclosing
# G → Global
# B → Built-in

# 1. Local: Python first checks the current function.
x = 10

def my_function():
    x = 20
    print(x)

my_function()
# Python finds x = 20 in the local scope, so it stops searching.

# 2. Enclosing: This happens when you have a function inside another function.
x = 10

def outer():
    x = 30

    def inner():
        print(x)

    inner()

outer()
# inner() doesn't have its own x, so Python searches the enclosing function, outer().


# 3. G → Global
# If Python can't find the variable locally or in an enclosing function, it checks the global scope.
x = 50

def my_function():
    print(x)

my_function()
# There is no local x, so Python finds the global x.

# 4. B → Built-in
# Finally, Python checks its built-in names.
# For example: print(len("hello"))
# Other examples include: 
# print()
# len()
# sum()
# max()
# min()
# type()