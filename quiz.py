import random
def load_questions(path):
    questions = []
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                if "|" not in line:
                    print("Skipping invalid line:", line)
                    continue
                question, answer = line.split("|", 1)
                question = question.strip()
                answer = answer.strip()
                if not question or not answer:
                    print("Skipping invalid line:", line)
                    continue
                questions.append({  "question": question,  "answer": answer })
    except FileNotFoundError:
        print("Error: questions.txt file not found!")
        return []
    return questions

def ask_question(q):

    print("\n" + q["question"])
    user_answer = input("Your answer: ")
    correct_answer = q["answer"]
    user_answer = user_answer.strip().lower()
    correct_answer = correct_answer.strip().lower()
    if user_answer == correct_answer:
        print("Correct answer!")
        return True
    else:
        print("Wrong answer!")
        print("Correct answer:", q["answer"])
        return False

def start_quiz():
    questions = load_questions("questions.txt")
    if not questions:
        print("No valid questions available.")
        return
    print("================================")
    print("       QUIZCRAFT GAME")
    print("================================")
    random.shuffle(questions)
    print("\nTotal available questions:", len(questions))
    while True:
        try:
            count = int(input("How many questions do you want? "))
            if 1 <= count <= len(questions):
                break
            else:
                print("Enter a number between 1 and", len(questions))

        except ValueError:
            print("Please enter a valid number.")
            score = 0
            wrong_answers = []

    for i in range(count):
        print("------------------------------")
        print("Question", i + 1, "of", count)
        q = questions[i]
        result = ask_question(q)
        if result:
            score += 1
        else:
            wrong_answers.append(q)
    percentage = (score / count) * 100

    print("================================")
    print("          QUIZ RESULT")
    print("================================")
    print("Total questions:", count)
    print("Correct answers:", score)
    print("Wrong answers:", count - score)
    print("Your score:", str(score) + "/" + str(count))
    print("Percentage:", round(percentage, 2), "%")
    if wrong_answers:
        print("\nReview your wrong answers:")
        for q in wrong_answers:
            print("\nQuestion:", q["question"])
            print("Correct answer:", q["answer"])
    else:
        print("\nExcellent! All answers are correct!")
    print("================================")

while True:
    start_quiz()
    choice = input("\nPlay again? (y/n): ")
    
    if choice.strip().lower() != "y":
        print("\nThank you for playing QuizCraft!")
        break
