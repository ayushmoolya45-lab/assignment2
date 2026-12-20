import random

accounts = {}

security_questions = {
    1: "What is your favourite colour?",
    2: "What is your pet's name?",
    3: "What is your birthplace?",
    4: "What is your favourite food?"
}

denominations = {
    1: 10,
    2: 20,
    3: 50,
    4: 100,
    5: 200,
    6: 500
}


def create_account():
    print("\n--- CREATE ACCOUNT ---")
    name = input("Enter your name: ").strip()

    pin = input("Create a 4-digit PIN: ").strip()
    if len(pin) != 4 or not pin.isdecimal():
        print("Invalid PIN. PIN must contain exactly 4 digits.")
        return

    print("\nChoose a security question:")
    for number, question in security_questions.items():
        print(number, ".", question)

    try:
        sec_q = int(input("Enter your choice (1-4): "))
    except ValueError:
        print("Invalid choice.")
        return

    if sec_q not in security_questions:
        print("Invalid security question.")
        return

    sec_a = input("Enter your security answer: ").strip()

    # Generate a unique four-digit account number.
    while True:
        account_no = str(random.randint(1000, 9999))
        if account_no not in accounts:
            break

    accounts[account_no] = {
        "name": name,
        "PIN": pin,
        "sec_q": sec_q,
        "sec_a": sec_a,
        "balance": 0
    }

    print("\nAccount created successfully!")
    print("Your account number is:", account_no)
    print("Initial balance: Rs. 0")


def enter_card():
    print("\n--- BANKING SERVICES ---")
    account_no = input("Enter your card/account number: ").strip()

    if account_no not in accounts:
        print("Account not found.")
        return

    account = accounts[account_no]

    while True:
        print("\nWelcome,", account["name"])
        print("1. Change Name")
        print("2. Change PIN")
        print("3. Withdraw Money")
        print("4. Deposit Money")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            new_name = input("Enter the new name: ").strip()
            pin = input("Enter PIN to verify: ").strip()

            if pin == account["PIN"]:
                account["name"] = new_name
                print("Name changed successfully.")
            else:
                print("Invalid PIN.")

        elif choice == "2":
            current_pin = input("Enter the current PIN: ").strip()
            new_pin = input("Enter the new 4-digit PIN: ").strip()
            confirm_pin = input("Confirm the new PIN: ").strip()

            if current_pin != account["PIN"]:
                print("Incorrect current PIN.")
            elif len(new_pin) != 4 or not new_pin.isdecimal():
                print("New PIN must be exactly 4 digits.")
            elif new_pin != confirm_pin:
                print("PIN confirmation does not match.")
            else:
                account["PIN"] = new_pin
                print("PIN changed successfully.")

        elif choice == "3":
            pin = input("Enter your PIN: ").strip()

            if pin != account["PIN"]:
                print("Incorrect PIN.")
                continue

            try:
                amount = int(input("Enter amount to withdraw (Rs.): "))
            except ValueError:
                print("Enter a valid amount.")
                continue

            if amount <= 0:
                print("Amount must be greater than zero.")
            elif amount <= account["balance"]:
                account["balance"] -= amount
                print("Please collect your money.")
                print("Updated balance: Rs.", account["balance"])
            else:
                print("Insufficient balance.")

        elif choice == "4":
            print("\nSelect denomination:")
            for option, value in denominations.items():
                print(f"{option}. Rs. {value}")

            try:
                option = int(input("Select option (1-6): "))
                if option not in denominations:
                    print("Invalid denomination.")
                    continue

                quantity = int(input("Enter quantity of notes: "))
            except ValueError:
                print("Enter valid numbers.")
                continue

            if quantity <= 0:
                print("Quantity must be greater than zero.")
            else:
                deposit_amount = denominations[option] * quantity
                account["balance"] += deposit_amount
                print("Amount deposited: Rs.", deposit_amount)
                print("Updated balance: Rs.", account["balance"])

        elif choice == "5":
            break

        else:
            print("Invalid choice. Please try again.")


def delete_account():
    print("\n--- DELETE ACCOUNT ---")
    account_no = input("Enter your card/account number: ").strip()

    if account_no not in accounts:
        print("Account not found.")
        return

    account = accounts[account_no]
    pin = input("Enter your PIN: ").strip()

    if pin != account["PIN"]:
        print("Invalid PIN. Account not deleted.")
        return

    question_no = account["sec_q"]
    print("Security question:", security_questions[question_no])
    answer = input("Enter your security answer: ").strip()

    if answer.casefold() == account["sec_a"].casefold():
        del accounts[account_no]
        print("Account deleted successfully.")
    else:
        print("Incorrect security answer. Account not deleted.")


# Main menu
while True:
    print("\n========== BANKING SYSTEM ==========")
    print("1. Create Account")
    print("2. Enter Card Number")
    print("3. Delete Account")
    print("4. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        create_account()
    elif choice == "2":
        enter_card()
    elif choice == "3":
        delete_account()
    elif choice == "4":
        print("Thank you for using our banking system.")
        break
    else:
        print("Invalid choice. Please try again.")