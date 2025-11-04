distance = int(input("Enter the distance you want to travel (in km): "))

if distance <= 0:
    print("Please enter a valid distance")
    exit()

if distance < 3:
    transport = "Walk"
elif distance <= 15:
    transport = "Bike"
else:
    transport = "Car"

print("You should use a", transport, "to travel", distance, "km.")