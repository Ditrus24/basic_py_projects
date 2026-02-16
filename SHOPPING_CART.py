foods = []
prices = []
total = 0

while True:
   food = input("Enter food: ")
   price = float(input("Enter price: "))
   foods.append(food)
   prices.append(price)
   total += price
   more = input("Do you want to add more? (y/n): ")
   if more == 'n':
      break

print("Your shopping cart:")
for i in range(len(foods)):
   print(foods[i], prices[i])

print("Total price: ", total)









   