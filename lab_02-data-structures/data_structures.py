"""Python Lab 02 — Data structures and their manipulations."""

from collections import Counter, defaultdict, deque, namedtuple
import copy
import itertools

print("=== 1. Variables / types ===")
integer_var = 10
float_var = 3.14
string_var = "Hello, Python!"
print("Integer:", integer_var)
print("Float:", float_var)
print("String:", string_var)

print("\n=== 2–6. Tuples ===")
sample_tuple = (1, 2, 3, "Python", 4.5)
print("Sample Tuple:", sample_tuple)
print("First element:", sample_tuple[0])
print("Last element:", sample_tuple[-1])
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
concatenated_tuple = tuple1 + tuple2
print("Concatenated Tuple:", concatenated_tuple)
print("Sliced Tuple:", sample_tuple[1:4])
del concatenated_tuple  # entire tuple only

tuple_list = [(1, 2), (3, 4), (1, 5), (6, 7)]
target = 1
filtered_tuples = [t for t in tuple_list if target in t]
print("Filtered Tuples:", filtered_tuples)

print("\n=== 8. Dictionaries ===")
sample_dict = {"name": "Alice", "age": 25, "city": "New York"}
print("Name:", sample_dict["name"])
print("Age:", sample_dict.get("age"))
sample_dict["profession"] = "Engineer"
print("Updated Dictionary:", sample_dict)
del sample_dict["city"]
print("After Deletion:", sample_dict)

print("\n=== 9. zip ===")
keys = ["name", "age", "city"]
values = ["Bob", 30, "Los Angeles"]
zipped_dict = dict(zip(keys, values))
print("Zipped Dictionary:", zipped_dict)

print("\n=== 10. List comprehensions ===")
squares = [x**2 for x in range(10)]
print("Squares:", squares)

print("\n=== 11. Sets ===")
sample_set = {1, 2, 3, 4, 4}
print("Set:", sample_set)
sample_set.add(5)
print("After Adding:", sample_set)
sample_set.remove(3)
print("After Removing:", sample_set)

print("\n=== 12. enumerate ===")
names = ["Alice", "Bob", "Charlie"]
for index, name in enumerate(names):
    print(f"Index {index}: {name}")

print("\n=== 13. Exception handling ===")
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

print("\n=== 14. Sorting ===")
unsorted_list = [5, 3, 8, 1, 2]
print("Sorted List:", sorted(unsorted_list))
unsorted_tuple = (5, 3, 8, 1, 2)
print("Sorted Tuple:", tuple(sorted(unsorted_tuple)))
sample_dict = {"name": "Alice", "age": 25, "city": "New York"}
print("Sorted Keys:", sorted(sample_dict))
# Sort only comparable string values for demo (mixed types fail)
str_only = {"name": "Alice", "city": "New York", "job": "Engineer"}
print("Sorted by values (str dict):", dict(sorted(str_only.items(), key=lambda item: item[1])))

print("\n=== 15. Shallow vs deep copy ===")
original_list = [[1, 2], [3, 4]]
shallow_copy = original_list.copy()
shallow_copy[0][0] = 99
print("Original List (Shallow Copy):", original_list)
original_list = [[1, 2], [3, 4]]
deep_copy = copy.deepcopy(original_list)
deep_copy[0][0] = 99
print("Original List (Deep Copy):", original_list)

print("\n=== 16. Stack (list) ===")
stack = []
stack.append(10)
stack.append(20)
stack.append(30)
print("Stack after pushes:", stack)
stack.pop()
print("Stack after a pop:", stack)

print("\n=== 17. Queue (deque) ===")
queue = deque()
queue.append(10)
queue.append(20)
queue.append(30)
print("Queue after enqueues:", queue)
queue.popleft()
print("Queue after a dequeue:", queue)

print("\n=== 18. defaultdict ===")
default_dict = defaultdict(int)
default_dict["a"] += 1
default_dict["b"] += 2
print("DefaultDict:", dict(default_dict))

print("\n=== 19. Counter ===")
sample_list = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
print("Element Frequency:", Counter(sample_list))

print("\n=== 20. Merging dictionaries ===")
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
dict1_copy = dict1.copy()
dict1_copy.update(dict2)
print("Merged Dictionary (update):", dict1_copy)
print("Merged Dictionary (unpacking):", {**dict1, **dict2})

print("\n=== 21. itertools ===")
counter = itertools.count(start=1, step=2)
print("First 5 values from count:")
for _ in range(5):
    print(next(counter))
items = ["A", "B", "C"]
print("Permutations:", list(itertools.permutations(items)))
print("Combinations:", list(itertools.combinations(items, 2)))

print("\n=== 22. namedtuple ===")
Person = namedtuple("Person", "name age city")
person = Person(name="Alice", age=25, city="New York")
print("Person's Name:", person.name)
print("Person's Age:", person.age)
print("Person's City:", person.city)

print("\nLab 02 complete.")
