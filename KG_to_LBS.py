weight = float(input("Enter your weight\n"))
unit = input("Enter the unit of weight: KG or LBS(K or L)\n")

if unit == "K":
    print(f"Your weight in LBS is {weight * 2.20462}")
elif unit == "L":
    print(f"Your weight in KG is {weight / 2.20462}")
else:
    print("Invalid unit")
    