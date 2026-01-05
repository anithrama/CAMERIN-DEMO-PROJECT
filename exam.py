import time

def conduct_exam(questions, time_limit=60):
    print("===== EXAM STARTED =====")
    print(f"Time Limit: {time_limit} seconds")
    print("Note: Exam auto-submits when time expires.\n")

    start_time = time.time()
    answers = []

    for index, q in enumerate(questions):
        current_time = time.time()
        elapsed_time = current_time - start_time
        remaining_time = int(time_limit - elapsed_time)

        # ⛔ Time expired → auto submit
        if remaining_time <= 0:
            print("\n⏱️ Time Over! Auto submitting exam...\n")
            break

        print(f"Question {index + 1}: {q['question']}")
        for opt in q["options"]:
            print(opt)

        print(f"Remaining Time: {remaining_time} seconds")

        ans = input("Your Answer (A/B/C/D): ").strip().upper()
        answers.append(ans)
        print()

    return answers
