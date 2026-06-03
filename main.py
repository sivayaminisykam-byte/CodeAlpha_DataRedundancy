emails = []

while True:
    email = input("Enter email: ")

    if email in emails:
        print("Duplicate Email Found!")
    else:
        emails.append(email)
        print("Email Added Successfully!")

    choice = input("Continue? (y/n): ")

    if choice.lower() == "n":
        break