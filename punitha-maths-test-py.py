import random
import time

def create_question(min_num, max_num):
    number1 = random.randint(min_num, max_num)
    number2 = random.randint(min_num, max_num)
    operator = random.choice(["+", "-"])
    return str(number1) + " " + operator + " " + str(number2)

def ask_question(question):
    before_answering = time.time()
    answer = int(input("What is " + question + "? "))
    after_answering = time.time()
    time_taken = int(after_answering - before_answering)
    right_answer = eval(question)
    correct_check = (answer == right_answer)
    return (correct_check, time_taken)
print("Welcome to Punitha's Maths Test! Good Luck!")

while True:
    difficulty = input("Choose difficulty:\n1) Easy\n2) Medium\n3) Hard\n")
    if difficulty in ["1", "2", "3"]:
        break
    else:
        print("Invalid choice try again! Enter 1, 2 or 3.")

if difficulty == "1":
    questions = 5
    max_num = 10
    level = "Easy"
elif difficulty == "2":
    questions = 10
    max_num = 20
    level = "Medium"
else:
    questions = 15
    max_num = 50
    level = "Hard"

print("You selected", level, "mode.")

score = 0
correct_list = []
time_list = []
question_list = []

for i in range(1, questions + 1):
    print("\nScore:", score)
    print("Question", i, "of", questions, ":")

    if i == questions:
        print("Challenge question!")
        question = create_question(max_num, max_num * 2)
    else:
        question = create_question(max_num // 2, max_num)

    correct, seconds = ask_question(question)
    correct_list.append(correct)
    time_list.append(seconds)
    question_list.append(question)

    if correct:
        points = max(1, 10 - seconds)
        print("Correct! You took", seconds, "second(s) -", points, "point(s) awarded.")
        score += points
    else:
        points = 0
        print("Incorrect answer! You took", seconds, "second(s) -", points, "point(s) awarded.")

    correct_count = sum(correct_list)
average_time = sum(time_list) / questions
percentage = (correct_count / questions) * 100

print("\n--- Test Summary ---")
print("Final Score:", score)
print(f"Correct Answers: {correct_count} / {questions} ({percentage:.1f}%)")
print(f"Average Response Time: {average_time:.1f} seconds")

if correct_count == questions:
    print("You're a Maths Master!")





