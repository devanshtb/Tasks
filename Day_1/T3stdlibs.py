"""In Python a module is a file containing Python code (definitions and statements)"""
# 1 os module
import os

print("Current Working Directory:", os.getcwd())
print("List of files:", os.listdir())
print("OS Name:", os.name)
print()


#2 sys module
import sys

print("Python Version:", sys.version)
print("Command-line arguments:", sys.argv)
print("Platform:", sys.platform)
print()


# 3 random module
import random

print("Random integer (1-10):", random.randint(1, 10))
print("Random float (0-1):", random.random())
print("Random choice:", random.choice(["apple", "banana", "cherry"]))
random.shuffle([1, 2, 3, 4, 5])
print()


#  4 math MODULE 

import math

print("Square Root:", math.sqrt(16))
print("Power:", math.pow(2, 3))
print("Factorial:", math.factorial(5))
print("Pi value:", math.pi)
print()


#5 datetime MODULE
from datetime import datetime

now = datetime.now()
print("Right Now Date & Time:", now)
print("Year:", now.year)
print("Formatted Date:", now.strftime("%d-%m-%Y"))
print()

