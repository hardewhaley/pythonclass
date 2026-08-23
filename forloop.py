# A for loop is used for iterating over each item in a sequence (i.e list, set, tuples, dictionary)
fruits = ["Banana", "Mango", "Pear", "Watermelon"]
for fruit in fruits:
    print("I want to eat", fruit)

numbers = (1, 2, 3, 4, 5, 6, 7)
for num in numbers:
    even = (2 * num)
    print(even)

gadget = {"Laptop", "Phone", "Power Bank", "Airpod"}
for equip in gadget:
    print(equip)
for quip in "Laptop":
    print(quip)

# Break statement is used to stop a for loop
fruits = ["Banana", "Mango", "Pear", "Watermelon"]
for fruit in fruits:
    print("I want to eat", fruit)
    if fruit == "Pear":
        break

numbers = (1, 2, 3, 4, 5, 6, 7)
for num in numbers:
    even = (2 * num)
    print(even)
    if num == 4:
        break

# Continue statement is used to skip a particular iteration and move to the next one
# NOTE: IT DOES NOT STOP THE ENTIRE LOOP
numbers = (1, 2, 3, 4, 5, 6, 7)
for num in numbers:
    even = (2 * num)
    if num == 4:
        continue
    print(even)

fruits = ["Banana", "Mango", "Pear", "Watermelon", "Pineapple", "Cherry", "Orange"]
for fruit in fruits:
    if fruit == "Watermelon":
        continue
    print("I want to eat", fruit)


# range() function is used to generate a sequence of number
#  Example: range(5). it means give me numbers starting from 0 up to 5 but not including 5 itself
# range(0, 5) start is 0, stop is 5
# range(2, 3) start is 2, stop is 3
# for num in range(5):
#     print(num)

for num in range(3, 8):
    print(num)

# range(start, stop, step)
for num in range(1, 30, 2):
    print(num)
else:
    print("Finally, We are done!!!")
# The else block runs when the for loop finishes normally without hitting break.
# We can also count backward using negative steps ( meaning keep decreasing base on the step indicated there)
for num in range(29, 0, -2):
    print(num)
    if num == 9:
        break

names = ["John", "David", "Sade", "Bola", "Ade", "Ola"]
for name in names:
    if name == "Tunde":
        print("Tunde if found")
        break
    else:
        print("Tunde is not found!")


# NESTED LOOP: it is simple a loop inside a loop
# The "inner loop" will be executed one time for each iteration of the "outer loop"
# Classroom 1
#     Student 1
#     Student 2

# Classroom 2
#     Student 1
#     Student 2

# Classroom 3
#     Student 1
#     Student 2
for a in range(3):
    for b in range(3):
        print(a,b)

for i in range(1, 13):
    for j in range(1, 13):
        print(f"({i} * {j})")
    else:
        print("We have printed the multiplication table from 1 to 12")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for num in numbers:
    print(2 * num)
    if num == 4:
        break

count = 0
for num in range(1, 10):
    if num % 2 == 0:
        count += 1
        print(num)
print(f"We have {count} even number")