questions = [
    {
        "question": "What is 2 + 2?",
        "options": ["2", "3", "4", "5"],
        "correct_answer": "4"
    },
    {
        "question": "Capital of Nigeria?",
        "options": ["Lagos", "Abuja", "Kano", "Ibadan"],
        "correct_answer": "Abuja"
    },
    {
        "question": "Python is a?",
        "options": ["Snake", "Language", "Car", "Food"],
        "correct_answer": "Language"
    }
]

score = 0

for q in questions:
    print(q["question"])
    print(q["options"])

    answer = input("Your answer: ")

    if answer == q["correct_answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")

def calculate_percentage(score, total):
    return (score / total) * 100

percentage = calculate_percentage(score, len(questions))

print("Score:", score)
print("Percentage:", percentage)

if percentage >= 50:
    print("PASS")
else:
    print("FAIL")