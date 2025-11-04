n = int(input("Enter a number: "))

def factorial(n):
    """Returns the factorial of a number."""
    if n == 0 or n ==1:
        return 1
    else:
        return n * factorial(n - 1)
    
print(f"The factorial of {n} is {factorial(n)}")
