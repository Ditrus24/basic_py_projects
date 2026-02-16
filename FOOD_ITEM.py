menu = {
    "pizza": 500,
    "burger": 200, 
    "chips": 100,
    "soda": 100,
    "icecream": 150,
    "frankie": 200,
    "fries": 150,
}

cart = []
total = 0

print("-------MENU-------")
for key, value in menu.items():
    print(f"{key} : {value}")
print("------------------")

while True:
    food = input("Select your item (q to quit): ").lower()
    if food == "q":
        break
    elif food in menu:
        cart.append(food)
    else:
        print("Please name something from our list...")

# Calculate the total
for item in cart:
    total += menu[item]

print(f"Your cart: {cart}")
print(f"Total: {total}")