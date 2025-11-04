weather = input("What is the weather like (Sunny, Rainy, Snowy)? ")

if weather.lower() == "sunny":
    activity = "Go for a walk"
elif weather.lower() == "rainy":
    activity = "Read a book"
elif weather.lower() == "snowy":
    activity = "Build a snowman"
else:
    exit("Invalid weather type")

print("Suggested activity:", activity)