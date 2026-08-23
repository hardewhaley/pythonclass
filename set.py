# A set is a collection of item which is unordered, unchangeable(but u can add or remove item in set), and it dows allow duplicate values. they are always created with curly bracket {}
thisset = {"apple", "banana", "cherry"}
print(thisset)
# Set always ignore the duplicate values
thisset = {"apple", "banana", "cherry", "apple"}
print(thisset)

# A set set can be of any data type and a single set can contain different data type
set1 = {"apple", "banana", "cherry"}
set2 = {1, 5, 7, 9, 3}
set3 = {True, False, False}
print(type(set1))
print(type(set2))
print(type(set3))

sett = {"apple", True, 5.6, 9}
print(sett)

# We can use a set() constructor to create set
pattern = set(("Different", "Same"))
print(pattern)

# You cannot access a set but we can loop through it using a for loop or ask for the specific item present in the set
thisset = {"apple", "banana", "cherry"}
for x in thisset:
  print(x)

thisset = {"apple", "banana", "cherry"}
print("banana" in thisset)

# We can add item to a set using add() method
my_set = {"Phone", "Laptop"}
my_set.add("Power Bank")
print(my_set)
# if we want to a set to the current set, we will use update()
my_set = {"Phone", "Laptop"}
our_set = {"PowerBank", "iPad"}
my_set.update(our_set)
print(my_set)

# we can remove a specified item from a using the remove() or discard method
my_set = {"Phone", "Laptop"}
my_set.remove("Phone")
print(my_set)

my_set = {"Phone", "Laptop"}
my_set.discard("Laptop")
print(my_set)

# We can use pop() method to remove an item but it remove the last item
thisset = {"apple", "banana", "cherry"}
thisset.pop()
print(thisset)

# We can use clear() method to empty a set (i.e it always return an empty set)
thisset = {"apple", "banana", "cherry"}
thisset.clear()
print(thisset)

# Join Two Sets
# There are several ways to join two or more sets in Python.
# You can use the union() method that returns a new set containing all items from both sets, or the update() method that inserts all the items from one set into another
set1 = {"apple", "banana", "cherry"}
set2 = {1, 5, 7, 9, 3}
set3 = set1.union(set2)
print(set3)
# OR
set1 = {"apple", "banana", "cherry"}
set2 = {1, 5, 7, 9, 3}
set1.update(set2)
print(set1)

# Keep ONLY the Duplicates
# The intersection_update() method will keep only the items that are present in both sets.
sety = {"apple", "banana", "cherry", 5}
setty = {"Banana", "Pear", "Cherry", 5}
sety.intersection_update(setty)
print(sety)

# The intersection() method will return a new set, that only contains the items that are present in both sets.
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}
z = x.intersection(y)
print(z)

# The symmetric_difference_update() method will keep only the elements that are NOT present in both sets.
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}
x.symmetric_difference_update(y)
print(x)

# The symmetric_difference() method will return a new set, that contains only the elements that are NOT present in both sets.
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}
z = x.symmetric_difference(y)
print(z)

# Code challenge
colors = {"red", "green", "blue"}
print(colors)
colors.add("yellow")
colors.discard("green")
print(len(colors))