password = "admin123"
attempts = 3

while attempts > 0:
    entered = input("Enter password: ")

    if entered == password:
        print("Access granted!")
        break
    else:
        attempts -= 1
        print("Wrong password.")
        print("Attempts left:", attempts)

if attempts == 0:
    print("Account locked.")

