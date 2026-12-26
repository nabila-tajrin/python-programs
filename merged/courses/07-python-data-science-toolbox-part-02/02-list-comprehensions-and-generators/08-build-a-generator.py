def get_lengths(input_list):
    """Generator function that yields the length of the strings in input_list."""
    for person in input_list:
        yield len(person)

for value in get_lengths(['frodo', 'samwise', 'merry', 'aragorn', 'legolas', 'boromir', 'gimli']):
    print(value)
