from auth import login
from questions import load_questions
from exam import conduct_exam
from evaluation import evaluate_exam
from storage import save_result

def main():
    print("===== ONLINE EXAMINATION SYSTEM =====")

    username = login()
    if not username:
        return

    questions = load_questions()
    answers = conduct_exam(questions)

    score, percentage, result = evaluate_exam(questions, answers)

    print("===== RESULT =====")
    print(f"Score      : {score}/{len(questions)}")
    print(f"Percentage : {percentage:.2f}%")
    print(f"Result     : {result}")

    save_result(username, score, percentage, result)
    print("\nResult saved successfully!")

if __name__ == "__main__":
    main()
