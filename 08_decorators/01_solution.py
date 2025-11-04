## Decorators in Python: Decorators are a powerful feature in Python that allows you to modify the behavior of functions or methods. They are often used for logging, access control, instrumentation, and caching.
## A decorator is a function that takes another function as an argument, extends its behavior, and returns a new function.

import time 

def timer(func):
    """A decorator that measures the execution time of a function."""
    def wrapper(*args, **kwargs):
        start = time.time()  # Record the start time
        result = func(*args, **kwargs)  # Call the original function
        end = time.time()  # Record the end time
        print(f"{func.__name__} ran in {end - start} time.")
        return result  # Return the result of the original function
    return wrapper

@timer
def example_function(n):
    time.sleep(n)  # Simulate a time-consuming task

example_function(2)  # This will print the execution time of example_function