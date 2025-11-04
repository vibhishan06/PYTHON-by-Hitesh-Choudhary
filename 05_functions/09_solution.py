def even_generator(limit):
    """Generates even numbers up to a specified limit."""
    for i in range(2, limit + 1, 2):
        yield i

for num in even_generator(20):
    print(num)