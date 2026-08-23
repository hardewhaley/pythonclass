# Dictionaries are used to store data values in key:value pairs
# They are ordered, changeable and do not allow duplicate values, they are written in curlly bracket {}.
my_dict = {
    "name": "AdedokuN Muhammed",
    "age": 20,
    "gender": "Male"
}
print(my_dict)
print(my_dict["age"])

# Dictionary can be of any data type
# we use len() method to get number of items in a dictionary
# we can use dict() to create a new dict

# we can access a dictionary through their key name in square bracket
my_dict = {
    "name": "AdedokuN Muhammed",
    "age": 20,
    "gender": "Male"
}
print(my_dict)
print(my_dict["gender"])
# we can also use get() method to access a dictionary
thisdict =	{
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict.get("year")
print(x)

# key() will always return the dictionary keys
x = thisdict.keys()
print(x)

car = {
    "brand": "Benz",
    "model": "AMG",
    "year": 2023 
}
car["color"] = "Blue"
x = car.keys()
print(x)

# values() will return all the values in the dictionary
x = car.values()
print(x)

# items() return the dict item as tuple in a list
x = car.items()
print(x)
if "model" in car:
  print("Yes, 'model' is one of the keys in the thisdict dictionary")

# we use update() to change an item in a dictionary
car.update({"year": 2026})
print(car)









email = "ade@gmail.com"

person = {
  "name": "Muhammed",
  "age": 20,
  "status": True,
  "email": email
}
print(person)
print(person["name"])
m_key = person.keys()
print(m_key)
m_key = person.values()
print(m_key)
person["gender"] = "Male"
print(person)

person = [
  {
  "name": input("Enter your name "),
  "age": 20,
  "status": True,
  "email": email
  },
#   {
#   "name": "Adewale",
#   "age": 22,
#   "status": False,
#   "email": email
#   }
]
