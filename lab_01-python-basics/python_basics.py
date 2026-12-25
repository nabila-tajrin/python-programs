"""Python Lab 01 — Basics (variables, control flow, collections, OOP intro)."""

print("=== 1. Introduction ===")
print("Welcome to Python Basics!")

print("\n=== 2. Variables and data types ===")
name = "Alice"
age = 25
height = 5.4
is_student = True
print(f"Name: {name}, Age: {age}, Height: {height}, Is Student: {is_student}")

print("\n=== 3. Basic operators ===")
a, b = 10, 3
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Modulo:", a % b)
print("Is a equal to b?", a == b)
print("Logical AND:", a > 5 and b < 5)
c = a + b
print("Value of c:", c)

print("\n=== 4. Conditionals ===")
number = 7
if number > 10:
    print("The number is greater than 10.")
elif number == 10:
    print("The number is exactly 10.")
else:
    print("The number is less than 10.")

print("\n=== 5. Loops ===")
print("FOR LOOP:")
for i in range(5):
    print(f"Iteration {i + 1}")
print("WHILE LOOP:")
count = 0
while count < 3:
    print(f"While loop count: {count}")
    count += 1

print("\n=== 6. Functions ===")

def greet(person: str) -> str:
    return f"Hello, {person}!"

print(greet("Alice"))

print("\n=== 7. Lists ===")
fruits = ["Apple", "Banana", "Cherry"]
print("First fruit:", fruits[0])
fruits.append("Date")
print("Updated List:", fruits)
fruits.remove("Banana")
print("List after removal:", fruits)
for fruit in fruits:
    print("Fruit:", fruit)

print("\n=== 8. Dictionaries ===")
student = {"name": "Alice", "age": 25, "grade": "A"}
print("Name:", student["name"])
student["subject"] = "Math"
print("Updated Dictionary:", student)
for key, value in student.items():
    print(f"{key}: {value}")

print("\n=== 9. Tuples and sets ===")
coordinates = (10, 20, 30)
print("Coordinates Tuple:", coordinates)
unique_numbers = {1, 2, 3, 3, 2}
print("Unique Numbers Set:", unique_numbers)

print("\n=== 10. File handling ===")
with open("example.txt", "w", encoding="utf-8") as file:
    file.write("Hello, this is a file.\n")
with open("example.txt", "r", encoding="utf-8") as file:
    print("File Content:")
    print(file.read())

print("\n=== 11. Exception handling ===")
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print("Error:", e)
finally:
    print("Execution completed.")

print("\n=== 12. Classes and objects ===")

class Student:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def greet(self) -> str:
        return f"Hi, I am {self.name}, and I am {self.age} years old."

s = Student("Alice", 25)
print(s.greet())

print("\n=== 13. math library ===")
import math

print("Square Root of 16:", math.sqrt(16))
print("Pi Value:", math.pi)

print("\n=== 14. NumPy basics ===")
try:
    import numpy as np

    arr = np.array([1, 2, 3, 4, 5])
    print("NumPy Array:", arr)
    print("Mean of Array:", np.mean(arr))
except ImportError:
    print("(numpy not installed — skip)")

print("\n=== 15. Pandas basics ===")
try:
    import pandas as pd

    data = {"Name": ["Alice", "Bob"], "Age": [25, 30]}
    df = pd.DataFrame(data)
    print("DataFrame:")
    print(df)
except ImportError:
    print("(pandas not installed — skip)")

print("\n=== 16–18. Integer / comparison / logical ops ===")
x, y = 10, 3
print("Addition:", x + y, "Floor div:", x // y, "Modulo:", x % y)
a, b = 15, 10
print("a > b:", a > b, "a != b:", a != b)
x_bool, y_bool = True, False
print("AND:", x_bool and y_bool, "OR:", x_bool or y_bool, "NOT:", not x_bool)

print("\n=== 19. Type casting ===")
num = 100
print("String of 100:", str(num))
print("Int of '25':", int("25"))
print("Int part of 10.7:", int(10.7))

print("\n=== 20. eval() ===")
expression = "10 + 20 * 3"
print(f"Result of '{expression}':", eval(expression))

print("\n=== 21. Input (non-interactive defaults) ===")
# Use defaults so script runs without a terminal prompt
user_name = "nabila"
number = 6
print("Hello,", user_name)
print("Square of the number:", number ** 2)

print("\n=== 22–24. Strings ===")
name, age, height = "Alice", 25, 5.4
print(f"My name is {name}, I am {age} years old, and my height is {height} feet.")
price = 49.99
print("The price is {:.2f} dollars.".format(price))
print("Your score is %d out of 100." % 95)
text = "Python Basics"
print("Length:", len(text), "Upper:", text.upper(), "Slice[:6]:", text[:6])

print("\n=== 25–26. Extra integer / modulo ===")
num = 12345
print("Reversed:", int(str(num)[::-1]))
print(f"{num} is an {'even' if num % 2 == 0 else 'odd'} number.")
dividend, divisor = 20, 3
print(
    f"{dividend} is {'divisible' if dividend % divisor == 0 else 'not divisible'} by {divisor}."
)

print("\nLab 01 complete.")
