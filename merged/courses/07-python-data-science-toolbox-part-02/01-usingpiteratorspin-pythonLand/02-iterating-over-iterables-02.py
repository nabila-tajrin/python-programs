# Create an iterator for range(3): small_value
small_value = iter(range(3))

print(next(small_value))
print(next(small_value))
print(next(small_value))

for i in range(3):
    print(i)

googol = iter(range(10 ** 100))
print(next(googol))
print(next(googol))
print(next(googol))
print(next(googol))
print(next(googol))
