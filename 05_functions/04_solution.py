import math

def circles_stats(radius):
    """Returns the area and circumference of a circle given its radius."""
    area = math.pi * radius ** 2
    circumference = 2 * math.pi * radius
    return area, circumference

a, c = circles_stats(3)

print("Area:", a, "Circumference:", c)