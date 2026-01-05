def evaluate_exam(questions, answers):
    score = 0

    for i in range(len(answers)):
        if answers[i] == questions[i]["answer"]:
            score += 1

    total = len(questions)
    percentage = (score / total) * 100
    result = "PASS" if percentage >= 50 else "FAIL"

    return score, percentage, result
