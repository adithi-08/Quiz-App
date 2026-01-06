def load_questions(filename):
    questions = []

    try:
        with open(filename, "r") as file:
            for line in file:
                parts = line.strip().split("|")

                question = parts[0]
                options = parts[1:5]
                answer = int(parts[5])

                questions.append((question, options, answer))

    except FileNotFoundError:
        print("Question file not found!")

    return questions


def start_quiz(questions):
    score = 0
    total = len(questions)

    print("\n===== QUIZ STARTED =====\n")

    for i, (question, options, answer) in enumerate(questions, start=1):
        print(f"Q{i}. {question}")

        for idx, option in enumerate(options, start=1):
            print(f"{idx}. {option}")

        try:
            user_choice = int(input("Enter your choice (1-4): "))

            if user_choice == answer:
                print("Correct!\n")
                score += 1
            else:
                print("Wrong!\n")

        except ValueError:
            print("Invalid input. Question skipped.\n")

    print("===== QUIZ COMPLETED =====")
    print("Final Score:", score, "/", total)
    print("Result:", (score / total) * 100, "%")


def main():
    print("=== Python Quiz Application ===")

    questions = load_questions("questions.txt")

    if not questions:
        print("No questions found. Exiting...")
        return

    start_quiz(questions)


if __name__ == "__main__":
    main()
