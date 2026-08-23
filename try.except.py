# TRY AND EXCEPT; it is used to handle error in a program so the program doesn't crash when something is wrong
# "Try this code. if an error happens, don't crash it, handle it"
# try:
    # code that might cause an error
# except:
    # what to do if an error happens
# try:
#     number = int(input("Enter a number: "))
#     print(number)
# except:
#     print("Enter a valid number")

# # it is better to specify the type error youre expecting
# try:
#     number = int(input("Enter a number: "))
#     print(number)
# except ValueError:
#     print("Enter a valid number")

# try, except, else, and finally
# Python also gives us four useful parts
# try:
    # try this
# except:
    # if an error occurs
# else:
    # if NO error occurs
# finally:
    # always runs

# try:
#     number = int(input("Enter a number: "))
# except ValueError:
#     print("Invalid input")
# else:
#     print("You entered:", number)
# # finally:
#     print("Program finished")

# try:
#     num1 = int(input("Enter your number here "))
#     num2 = int(input("Enter your number here "))
#     print(num1 / num2)
# except ValueError:
#     print("Please enter number only")
# except ZeroDivisionError:
#     print("You cannot divide number by 0")


# Raise keyword is use to create error in python manually
# raise = i want python to show an error here
# age = 15
# if age < 18:
#     raise Exception("You must be 18 or older")

def square(number):
    if number < 0:
        raise ValueError("Number cannot be negative")

    return number * number
print(square(-5))