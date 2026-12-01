
import random
import string

password = {}

# Load existing passwords
try:
    with open("passwords.txt", "r") as file:
        for line in file:
            site, pwd = line.strip().split(":", 1)
            password[site] = pwd

except FileNotFoundError:
    pass


# Generate password
def generate_password():
    chars = string.ascii_letters + string.digits + string.punctuation
    generated_password = "".join(
        random.choice(chars) for _ in range(12)
    )
    return generated_password


# Main program
while True:

    print("\n----- Password Manager -----")
    print("1. Save Password")
    print("2. View Password")
    print("3. Generate Password")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Save password
    if choice == "1":

        site = input("Enter website: ")
        pwd = input("Enter password: ")

        password[site] = pwd

        with open("passwords.txt", "a") as file:
            file.write(f"{site}:{pwd}\n")

        print("Saved!")

    # View password
    elif choice == "2":

        if not password:
            print("No data found.")

        else:
            for site, pwd in password.items():
                print(site, ":", pwd)

    # Generate password
    elif choice == "3":

        print("Generated Password:", generate_password())

    # Exit
    elif choice == "4":

        print("Bye!")
        break

    else:
        print("Invalid choice!")
