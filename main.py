
import secrets
import string
from datetime import datetime


# --------------------------------
# 1. WELCOME SCREEN
# --------------------------------

def welcome():
    print("=" * 45)
    print("       SMART PASSWORD GENERATOR")
    print("       By: Chaitanya Salunke")
    print("=" * 45)


# --------------------------------
# 2. GET USER INFORMATION
# --------------------------------

def user_info():

    print("\n--- USER INFORMATION ---")

    name = input("Enter your full name: ").strip()
    birthdate = input("Enter birthdate (DD-MM-YYYY): ").strip()
    school = input("Enter school name: ").strip()

    if not name or not school:
        print("Name and school cannot be empty.")
        return None

    try:
        date = datetime.strptime(birthdate, "%d-%m-%Y")
    except ValueError:
        print("Invalid date! Use DD-MM-YYYY.")
        return None

    return name, date, school


# --------------------------------
# 3. PERSONALIZED DEMO SUGGESTIONS
# --------------------------------

def personalized_demo():

    details = user_info()

    if details is None:
        return

    name, date, school = details

    name_parts = name.lower().split()
    school_parts = school.lower().split()

    first_name = name_parts[0]
    last_name = name_parts[-1]

    first_school = school_parts[0]

    if len(school_parts) >= 2:
        high_school = "".join(school_parts[-2:])
    else:
        high_school = school_parts[0]

    day = date.strftime("%d")
    month = date.strftime("%m")
    year = date.strftime("%Y")

    suggestions = [
        first_name[:4].upper() + day + last_name.upper(),
        first_name + year + "school",
        last_name + first_name[:4].upper() + "@" + first_school,
        first_school.upper() + day + month + year + "*",
        high_school + "." + first_name
    ]

    print("\n--- PERSONALIZED DEMO SUGGESTIONS ---")

    for i, suggestion in enumerate(suggestions, start=1):

        random_number = secrets.randbelow(90) + 10
        final_suggestion = suggestion + str(random_number)

        print(f"{i}. {final_suggestion}")

    print("\nThese are demonstrations, NOT secure passwords.")


# --------------------------------
# 4. SECURE PASSWORD GENERATION
# --------------------------------

def password_generation(
    length=16,
    use_uppercase=True,
    use_lowercase=True,
    use_numbers=True,
    use_symbols=True
):

    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    symbols = "@#$!%&"

    selected_sets = []

    if use_uppercase:
        selected_sets.append(uppercase)

    if use_lowercase:
        selected_sets.append(lowercase)

    if use_numbers:
        selected_sets.append(digits)

    if use_symbols:
        selected_sets.append(symbols)

    if not selected_sets:
        raise ValueError("Select at least one character type.")

    if length < len(selected_sets):
        raise ValueError(
            "Password length is too short for selected options."
        )

    if length < 8:
        raise ValueError("Password length must be at least 8.")

    all_characters = "".join(selected_sets)

    # Include at least one character from each selected category.
    password = [
        secrets.choice(characters)
        for characters in selected_sets
    ]

    # Fill remaining positions.
    for _ in range(length - len(password)):
        password.append(secrets.choice(all_characters))

    # Securely shuffle the password.
    secrets.SystemRandom().shuffle(password)

    return "".join(password)


# --------------------------------
# 5. GET CHARACTER PREFERENCES
# --------------------------------

def get_password_options():

    print("\n--- CUSTOMIZE YOUR PASSWORD ---")

    print("1. Uppercase letters (A-Z)")
    print("2. Lowercase letters (a-z)")
    print("3. Numbers (0-9)")
    print("4. Special characters (@#$!%&)")

    print("\nEnter Y to include or N to exclude.")

    options = {}

    categories = [
        ("uppercase", "Uppercase letters"),
        ("lowercase", "Lowercase letters"),
        ("numbers", "Numbers"),
        ("symbols", "Special characters")
    ]

    for key, label in categories:

        while True:

            choice = input(f"{label}? (Y/N): ").strip().lower()

            if choice in ("y", "yes"):
                options[key] = True
                break

            elif choice in ("n", "no"):
                options[key] = False
                break

            else:
                print("Please enter Y or N.")

    if not any(options.values()):
        print("\nYou must select at least one character type.")
        return None

    return options


# --------------------------------
# 6. GENERATE SECURE SUGGESTIONS
# --------------------------------

def secure_suggestions():

    print("\n--- SECURE PASSWORD SUGGESTIONS ---")

    length_input = input(
        "Enter password length (minimum 8, default 16): "
    ).strip()

    if length_input == "":
        length = 16

    else:

        try:
            length = int(length_input)

        except ValueError:
            print("Please enter a valid number.")
            return

    if length < 8:
        print("Password length must be at least 8.")
        return

    options = get_password_options()

    if options is None:
        return

    if length < sum(options.values()):
        print(
            "Password length must be at least the number "
            "of selected character categories."
        )
        return

    print("\n--- GENERATED PASSWORDS ---")

    try:

        for i in range(1, 6):

            password = password_generation(
                length=length,
                use_uppercase=options["uppercase"],
                use_lowercase=options["lowercase"],
                use_numbers=options["numbers"],
                use_symbols=options["symbols"]
            )

            print(f"{i}. {password}")

        save_history(length, 5)

    except ValueError as error:

        print("Error:", error)


# --------------------------------
# 7. SAVE PASSWORD HISTORY
# --------------------------------

def save_history(length, count):

    current_time = datetime.now().strftime(
        "%d-%m-%Y %H:%M:%S"
    )

    with open("password_history.txt", "a") as file:

        file.write(
            f"Date: {current_time} | "
            f"Mode: Secure | "
            f"Passwords generated: {count} | "
            f"Length: {length}\n"
        )


# --------------------------------
# 8. VIEW PASSWORD HISTORY
# --------------------------------

def view_history():

    print("\n--- PASSWORD GENERATION HISTORY ---")

    try:

        with open("password_history.txt", "r") as file:

            history = file.read()

            if history.strip():
                print(history)

            else:
                print("No history available.")

    except FileNotFoundError:

        print("No password history found yet.")


# --------------------------------
# 9. CLEAR PASSWORD HISTORY
# --------------------------------

def clear_history():

    confirmation = input(
        "Are you sure you want to clear history? (Y/N): "
    ).strip().lower()

    if confirmation in ("y", "yes"):

        with open("password_history.txt", "w") as file:
            file.write("")

        print("Password history cleared.")

    else:

        print("Operation cancelled.")


# --------------------------------
# 10. MAIN MENU
# --------------------------------

def main():

    welcome()

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Personalized Demo")
        print("2. Generate Secure Passwords")
        print("3. View Password History")
        print("4. Clear Password History")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            personalized_demo()

        elif choice == "2":

            secure_suggestions()

        elif choice == "3":

            view_history()

        elif choice == "4":

            clear_history()

        elif choice == "5":

            print("\nThank you for using Smart Password Generator!")
            break

        else:

            print("Invalid choice! Please select 1-5.")


# --------------------------------
# 11. RUN THE PROGRAM
# --------------------------------

if __name__ == "__main__":
    main()
