questions = ("How many elements in periodic Table ?",
             "How many bones in human body ?",
             "How many hours in a week ? ",
             "How many days in a leap year ?")

options = (
    ("A. 117", "B. 119", "C. 118", "D. 120"),
    ("A. 208", "B. 206", "C. 207", "D. 206"),
    ("A. 178", "B. 172", "C. 168", "D. 162"),
    ("A. 364", "B. 365", "C. 367", "D. 366")
)

answers = ("C", "B", "C", "D")
guesses = []
score = 0
question_num = 0

for question in questions:
    print("------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Entr the Guess (A,B,C,D)").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        print("CORRECT!!")
    else:
        print("INCORRECT :(")
        print(f"{answers[question_num]} is the correct answer")

    question_num += 1
    
print("------------")
print("Results : ")

for answer in answers:
    print(answer, end="")

print()
print("------------")

print("Guesses were")

for guess in guesses:
    print(guess, end="")

