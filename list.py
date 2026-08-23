# List are used to stored mutiples values or item to a single variable.
# List are ordered, changeable and allow duplicate values
fruits = ["Mango", "Apple", "Cherry", "Pineapple"]
print(fruits)

# list allows duplicate values
colors = ["Red", "Black", "Green", "Black"]
print(colors)

# we use len() to determine the number items in a list
print(len(colors))

# list can be of may data type
list1 = [1, 2, 3, 5, 6]
list2 = [True, False, True, False]
list3 = ["Goat", "Hen", "Lion"]
list4 = [2.5, 5.6, 9.8, 10.9]
print(type(list1))
print(type(list2))
print(type(list3))
print(type(list4))

# A single list can contain different data type
lists = [1, "Greet", 5.9, True]
print(lists)

# We can use list() constructor to create list
my_list = list(("Pen", "Book", "Eraser", "Marker"))
print(my_list)

# we can access list item using their index number
print(my_list[2])
# negative index always start from the last item in a list
print(my_list[-1])

# range of index
# print(variablename[start:end])
# NOTE: The last item is always excluded
our_list = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(our_list[2:5])
print(our_list[4:])
print(our_list[:5])
# range of negative indexes
print(our_list[-4:-1])
print(our_list[-2:])
print(our_list[:-2])

# Checking if an item is in the list
gadget = ["laptop", "Phone", "iPad", "Airpod"]
if "charger" in gadget:
    print("Yes, it is part of it")
else:
    print("it is not there")

# We change the item in a list by using their index number
foods = ["Rice", "Amala", "Yam", "Spaghetti"]
foods[2] = "Beans"
print(foods)
foods[1:3] =["Bread", "Fufu"]
print(foods)

# We can insert a new items using insert() without replacing them
# variable.insert(index no, item you want to insert)
artist = ["Seyi Vibes", "Olamide", "Portable", "Muller"]
artist.insert(2, "BTS")
print(artist)

# We can add a new item to a list using "append()" method
# variable.append(item you want to add)
schools = ["Valencia", "LivinG Stone", "OBMS"]
schools.append("Royal Favour")
print(schools)

# We can append or add element from another list to the current list using "extend()" method
alphabet = ["b", "c", "d", "f"]
vowel = ["a", "e", "i", "o", "u"]
alphabet.extend(vowel)
print(alphabet)
# NOTE: We can use "extend()" method to append other data types like tuples, set etc
t_list = ["Love", "Emotion", "Anger"]
t_tuple = ("Loyalty", "Happiness")
t_list.extend(t_tuple)
print(t_list)

# We can remove a specified item in a list using "remove()" method
t_list = ["Love", "Emotion", "Anger"]
t_list.remove("Anger")
print(t_list)

# We can remove an item in a list using "pop()" mtehod by specifying the index number
# NOTE: If we do not specify the index number, the pop() method removes the last item
schools = ["Valencia", "LivinG Stone", "OBMS"]
schools.pop(1)
print(schools)

# We can delete the item in a list using "del" by specifying the index number and we can use it to delete the entire list
our_list = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
del our_list[0]
print(our_list)

# We use clear() method to empty the content of a list, but the list still remains
# clear() always returns an empty list []
colors = ["Red", "Black", "Green", "Black"]
colors.clear()
print(colors)

# We use sort() to arrange/sort the list alphanumerically, ascending
lst = [30, 70, 65, 12, 34, 89, 10999, 2345, 76]
lst.sort()
print(lst)
# we can sort in descending order by adding "reverse == True" to the sort() method
lst = [30, 70, 65, 12, 34, 89, 10999, 2345, 76]
lst.sort(reverse=True)
print(lst)
# sort() can be case sensitive i.e all capitalized words comes before any other words
news = ["vanguard", "Tribunal", "punch"]
news.sort()
print(news)

# if we want a case-insensitive sort function, use str.lower as a key function
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort(key = str.lower)
print(thislist)

# We use reverse() to reverse the order of a list
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.reverse()
print(thislist)

# We can use "copy()" and "list()" to make a copy of list
even = [2, 4, 6, 8, 10]
eveen = even.copy()
print(eveen)

odd = [1, 3, 5, 7, 19]
oddd = list(odd)
print(oddd)




# Code  Challenge 
colors = ["red", "green", "blue"]
print(colors[0])
colors[1] = "yellow"
colors.append("purple")
colors.remove("red")
print(colors)


# List comprehension
numbers = [1, 2, 3, 4, 5]
new_number = []
for num in numbers:
    new_number.append(num * 2)
print(new_number)

numbers = [1, 2, 3, 4, 5]
new_number =[num ** 2 for num in numbers]
print(new_number)

names = ["Ade", "Bola", "Sade"]
greeting = ["Hello " + name for name in names]
print(greeting)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
odd = [num for num in numbers if num % 2 == 1]
print(odd)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
prime =[num for num in numbers if num > 1 and all(num % i != 0 for i in range(2, num))]
print(prime)