# This is a comment in Python

# 1. Variables and Data Types
x = 10            # Integer
y = 3.14          # Float
name = "Alice"    # String
is_active = True  # Boolean

# 2. Lists (like arrays, but dynamic and can hold mixed types)
numbers = [1, 2, 3, 4, 5]
numbers.append(6)         # Add element
print(numbers[0])         # Access by index

# 3. Tuples (immutable lists)
point = (10, 20)

# 4. Dictionaries (key-value pairs, like maps in C++)
person = {"name": "Bob", "age": 25}
print(person["name"])

# 5. Control Flow
if x > 5:
    print("x is greater than 5")
elif x == 5:
    print("x is 5")
else:
    print("x is less than 5")

# 6. Loops
for i in range(5):        # 0 to 4
    print(i)

while x > 0:
    print(x)
    x -= 1

# 7. Functions
def greet(name):
    print(f"Hello, {name}!")  # f-string for formatting

greet("World")

# 8. Classes and Objects
class Animal:
    def __init__(self, name):
        self.name = name    # 'self' is like 'this' in C++

    def speak(self):
        print(f"{self.name} says hi!")

dog = Animal("Rex")
dog.speak()

# 9. Exception Handling
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
finally:
    print("Done.")

# 10. File I/O
with open("example.txt", "w") as f:   # 'with' handles closing automatically
    f.write("Hello, file!")

with open("example.txt", "r") as f:
    content = f.read()
    print(content)

# 11. List Comprehensions
squares = [i*i for i in range(5)]     # Creates [0, 1, 4, 9, 16]
print(squares)

# 12. Importing Modules
import math
print(math.sqrt(16))

# 13. Lambda Functions (anonymous functions)
add = lambda a, b: a + b
print(add(2, 3))

# 14. Main Guard (entry point)
if __name__ == "__main__":
    print("This runs only if the script is executed directly.")


    # --- Object-Oriented Programming (OOP) ---

# Inheritance
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def drive(self):
        print(f"{self.brand} is driving.")

class Car(Vehicle):  # Inherits from Vehicle
    def drive(self):
        print(f"{self.brand} car is driving fast!")

car = Car("Toyota")
car.drive()

# Polymorphism
vehicles = [Vehicle("Generic"), Car("Honda")]
for v in vehicles:
    v.drive()  # Calls the correct drive() method

# Abstract Classes
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        return self.side * self.side

sq = Square(5)
print(sq.area())

# --- Data Structures ---

# List (dynamic array)
lst = [1, 2, 3]
lst.append(4)

# Set (unique, unordered)
s = {1, 2, 3, 3}
s.add(4)

# Dictionary (hash map)
d = {"a": 1, "b": 2}
d["c"] = 3

# Tuple (immutable)
t = (1, 2, 3)

# Stack (LIFO)
stack = []
stack.append(1)
stack.append(2)
stack.pop()

# Queue (FIFO)
from collections import deque
queue = deque()
queue.append(1)
queue.append(2)
queue.popleft()

# --- Useful Python Features for Web Development ---

# List comprehensions
evens = [x for x in range(10) if x % 2 == 0]

# Generators (memory efficient)
def gen():
    for i in range(3):
        yield i
for val in gen():
    print(val)

# Decorators (used in Flask/Django)
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before function")
        result = func(*args, **kwargs)
        print("After function")
        return result
    return wrapper

@my_decorator
def hello():
    print("Hello!")

hello()

# --- File I/O ---
with open("data.txt", "w") as f:
    f.write("Web dev data")

# --- Virtual Environments ---
# Use 'python -m venv venv' to create, 'venv\\Scripts\\activate' to activate

# --- Flask Example ---
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, Flask!"

@app.route("/api/data", methods=["POST"])
def get_data():
    data = request.json
    return jsonify({"received": data})

# --- Django Example (models/views) ---
# models.py
from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()

# views.py
from django.shortcuts import render
from .models import Post

def post_list(request):
    posts = Post.objects.all()
    return render(request, "post_list.html", {"posts": posts})

# --- ORM Query Example ---
# posts = Post.objects.filter(title__contains="Python")

# --- Migrations ---
# python manage.py makemigrations
# python manage.py migrate

# --- Package Management ---
# pip install flask django requests

# --- JSON Handling ---
import json
data = {"a": 1}
json_str = json.dumps(data)
data2 = json.loads(json_str)

# --- Environment Variables ---
import os
secret = os.getenv("SECRET_KEY", "default")

# --- Type Hints ---
def add(a: int, b: int) -> int:
    return a + b

# --- Async Programming ---
import asyncio

async def main():
    await asyncio.sleep(1)
    print("Async done!")

# asyncio.run(main())

# --- Unit Testing ---
import unittest

class TestAdd(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

# if __name__ == "__main__":
#     unittest.main()

# --- Requirements File ---
# List dependencies in requirements.txt for pip

# --- Useful Libraries ---
# requests, flask, django, sqlalchemy, pandas, numpy, pytest

# This covers OOP, data structures, web dev basics, and Python features you'll use with Django/Flask.