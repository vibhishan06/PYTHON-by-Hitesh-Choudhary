def print_kwargs(**kwargs):
    """Prints the keyword arguments."""
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_kwargs(name="IronMan", power="Technology")
print_kwargs(name="Thor", power="Thunder", weapon="Mjolnir")