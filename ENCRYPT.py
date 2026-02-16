import string 
import random

char = string.punctuation + string.digits + string.ascii_letters + " "
char = list(char)

key = char.copy()
random.shuffle(key)

# print(f"char : {char}")
# print(f"key : {key}")

x = input("Enter Your Text: ")
print(f"This is your original message: ")

for i in x:
    



