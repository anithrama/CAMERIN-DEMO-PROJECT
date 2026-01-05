from datetime import datetime

def save_result(username, score, percentage, result):
    with open("results.txt", "a") as file:
        file.write(
            f"{username},{score},{percentage:.2f}%,{result},{datetime.now()}\n"
        )
