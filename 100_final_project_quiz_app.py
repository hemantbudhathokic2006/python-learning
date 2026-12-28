# Question 100: Build a quiz application.

QUESTIONS = [
    ("Which brackets create a list? ", "[]"),
    ("Which keyword defines a function? ", "def"),
    ("Which keyword starts an error handling block? ", "try"),
]


def run_quiz(questions):
    score = 0
    for question, answer in questions:
        if input(question).strip().lower() == answer:
            print("Correct")
            score += 1
        else:
            print("Wrong. Answer:", answer)
    return score


if __name__ == "__main__":
    print(f"Score: {run_quiz(QUESTIONS)}/{len(QUESTIONS)}")
