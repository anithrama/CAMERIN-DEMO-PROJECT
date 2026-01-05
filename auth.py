def login():
    print("\n===== STUDENT LOGIN =====")
    username = input("Enter Username: ").strip()
    password = input("Enter Password: ").strip()

    try:
        with open("students.txt", "r") as file:
            for line in file:
                user, pwd = line.strip().split(",")
                if username == user and password == pwd:
                    print("Login Successful!\n")
                    return username
    except FileNotFoundError:
        print("Error: students.txt file not found.")

    print("Invalid Username or Password!")
    return None
