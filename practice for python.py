print("Hello, world!")   # Output text
# This is a comment (ignored by Python)

name = "Aaliyah"     # String (text)
age = 20             # Integer (whole number)
pi = 3.14            # Float (decimal)
is_adult = True      # Boolean (True/False)


#strings 
word = "Python"
print(len(word))       # 6 (length)
print(word[0])         # P (first character)
print(word[0:3])       # Pyt (slice)
print(word.upper())    # PYTHON
print("Hi " + name)    # Concatenation

#math operaters 

x = 10
y = 3
print(x + y)   # 13
print(x - y)   # 7
print(x * y)   # 30
print(x / y)   # 3.333...
print(x // y)  # 3 (floor division)
print(x % y)   # 1 (remainder)
print(x ** y)  # 1000 (power)

#input 

name = input("Enter your name: ")
print("Hello,", name)

#if statements (booleans)

age = 18
if age >= 18:
    print("Adult")
else:
    print("Child")

#loop code (important so you dont keep typing the same thing over and over)

# For loop
for i in range(5):   #numbers in range from 0,1,2,3,4,5) I puts it in sequence 
    print(i)

# While loop
count = 0    #means start from 0
while count < 3:                    #Means keep looping as long as the condition is true 
    print("Count:", count)
    count += 1
  
  #list (something you can change)
  
fruits = ["apple", "banana", "cherry"]
print(fruits[0])        # apple
fruits.append("pear")   # add item
print(fruits)           # ['apple', 'banana', 'cherry', 'pear']

#Dictionaries In Python, a dictionary stores key → value pairs. (Great for storing information)

person = {"name": "Aaliyah", "age": 20}
print(person["name"])     # Aaliyah
person["city"] = "NYC"    # add key-value

#Functions

def greet(name):
    print("Hello,", name)

greet("Aaliyah Harrrrrrrr")

#importing modules

import math
print(math.sqrt(16))   # 4.0

import random
print(random.randint(1, 10))  # Random number
