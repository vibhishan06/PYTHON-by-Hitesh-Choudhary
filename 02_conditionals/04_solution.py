fruit = input("Enter the name of the fruit: ")
color = input("What color does the fruit have? ")

if fruit == "Banana":
    if color.lower() == "yellow":
        print("The fruit is ripe")
    elif color.lower() == "green":
        print("The fruit is not ripe")
    elif color.lower() == "brown":
        print("The fruit is overripe")

if fruit != "Banana":
    print("I don't have any information about that fruit")
    exit()