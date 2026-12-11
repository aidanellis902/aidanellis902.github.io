from pathlib import Path


CORRECT_ANSWERS = [
    "A", "C", "A", "A", "D",
    "B", "C", "A", "C", "B",
    "A", "D", "C", "A", "D",
    "C", "B", "B", "D", "A",
]


def main():
    answer_file = Path(__file__).with_name("student_answers.txt")
    with answer_file.open() as file:
        student_answers = [line.strip().upper() for line in file if line.strip()]

    if len(student_answers) != len(CORRECT_ANSWERS):
        raise ValueError(
            f"Expected 20 answers, but found {len(student_answers)}."
        )

    incorrect_questions = [
        question_number
        for question_number, (student, correct) in enumerate(
            zip(student_answers, CORRECT_ANSWERS), start=1
        )
        if student != correct
    ]
    correct_count = len(CORRECT_ANSWERS) - len(incorrect_questions)
    incorrect_count = len(incorrect_questions)

    if correct_count >= 15:
        print("The student passed the exam.")
    else:
        print("The student failed the exam.")

    print(f"Correctly answered questions: {correct_count}")
    print(f"Incorrectly answered questions: {incorrect_count}")
    print(f"Incorrect question numbers: {incorrect_questions}")


if __name__ == "__main__":
    main()