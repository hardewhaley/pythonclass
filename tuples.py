# Tuples is a collection of items that are ordered, unchangeable (meaning we can add or remove items after the tuples have been created) and allow duplicate values. they are written in a circle brackets.
my_tuple = ("Apple", "Mango", "Pear")
print(my_tuple)
print(len(my_tuple))

# This is a tuple
my_tuple = ("Goat",)
print(type(my_tuple))
# This is not a tuple
my_tuple = ("Goat")
print(type(my_tuple))

# Tuples can be of any data type and a single tuple can contains different data type
our_tuple = ("Books", 5.6, 2, True, True)
print(our_tuple)

#  We can use Tuple() constructor to create a tuple
our_tuple = tuple(("Goat", "Dog", "Cat"))
print(our_tuple)

# We can access tuple using their index number
thatlist = ("Fuoye", "Lasu", "Unilag", "Unilorin")
print(thatlist[2]) 
print(thatlist[-3])

# Range of indexes
thatlist = ("Fuoye", "Lasu", "Unilag", "Unilorin", "LAUTECH", "EKSU", "FUTA")
print(thatlist[2:5])
print(thatlist[-4:-2])

# Checking if an item is in the list
gadget = ("laptop", "Phone", "iPad", "Airpod")
if "iPad" in gadget:
    print("Yes, it is part of it")
else:
    print("it is not there")

# We can add an item to a tuples because they are immutable, but we can work around it and try to add item to the tuples by coverting the tuple into list and add the item to list and convert it back to tuples
m_tuple = ("laptop", "Phone", "iPad", "Airpod")
m_list = list(m_tuple)
m_list.append("Headset")
m_tuple = tuple(m_list)
print(m_tuple)

# we can do the same if we want to change an item in a tuple
m_tuple = ("laptop", "Phone", "iPad", "Airpod")
m_list = list(m_tuple)
m_list[2] = "Power Bank"
m_tuple = tuple(m_list)
print(m_tuple)

# we can add an item to a tuple by ading a tuple to a tuple
m_tuple = ("laptop", "Phone", "iPad", "Airpod")
s_tuple = ("Mouse",)
m_tuple += s_tuple
print(m_tuple)

# We cannot remove an item in a tuple but we can work around it by converting it to a list and we remove the item from the list then we convert it back to tuple
thattuple = ("Fuoye", "Lasu", "Unilag", "Unilorin", "LAUTECH", "EKSU", "FUTA")
thatlist = list(thattuple)
thatlist.remove("EKSU")
thattuple = tuple(thatlist)
print(thattuple)

# When we assign a values to a tuple, it is a called "packing"
# In python, we can change the values assign to the tuple to a variable
fruits = ("Mango", "Apple", "Pear", "Watermelon")
(am, a, good, boy) = fruits
print(am)
print(a)
print(good)
print(boy)

# If the number of variables is less than the number of values, you can add an  asterik * to the variable name and the values will be assigned to the variable as a list
fruits = ("Mango", "Apple", "Pear", "Watermelon")
(am, a, *good) = fruits
print(am)
print(a)
print(good)

# We can join two tuple together using the + operator
tuple1 = ("a", "b" , "c")
tuple2 = (1, 2, 3)
tuple3 = tuple1 + tuple2
print(tuple3)

# If you want to multiply the content of a tuple a given number of times, you can use the * operator
fruits = ("apple", "banana", "cherry")
mytuple = fruits * 3
print(mytuple)

# code challenge
fruits = ("Apple", "Banana", "Cherry")
print(fruits[1])
print(len(fruits))
a, b, c = fruits
print(b)
