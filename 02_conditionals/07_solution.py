order_size = str(input("Which coffe size do you want? (Small/Medium/Large): ")).lower()
extra_shot = True if input("Do you want an extra shot of espresso? (yes/no): ").lower() == "yes" else False

if extra_shot == True:
    coffee = order_size + " coffee with an extra shot of espresso"
else:
    coffee = order_size + " coffee"

print("You have ordered a", coffee)