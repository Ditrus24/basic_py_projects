temp = float(input("Enter the temperature: \n"))
unit = input("Enter the unit of temperature: C or F\n")

if unit == "C":
    print(f"Temperature in F is {temp * 9/5 + 32}")
elif unit == "F":
    print(f"Temperature in C is {(temp - 32) * 5/9}")
else:
    print("Invalid unit")
    