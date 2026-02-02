# expense tracker
def user_income():
    add_income = int(input("Enter your income:\n"))
    add_source = input("How did you aquire this money?\n")
    transaction.append(f"Income,{add_source},{add_income}")
    print("Income added")


def user_expense():
    add_expense = int(input("Enter your expense:\n"))
    add_details = input("Enter what you spent the money on\n")
    transaction.append(f"Expense,{add_details},{add_expense}")
    print("Expense added")


def view_all_transactions():
    if not transaction:
        print("No transactions found")
    else:
        balance = 0
        for i in transaction:
            print(i)
        for i in transaction:
            parts = i.split(",")
            if parts[0] == "Income":
                balance += int(parts[2])
            if parts[0] == "Expense":
                balance -= int(parts[2])
    print(f"This is your current balance: {balance}")
    return


def user_balance():
    if not transaction:
        print("No balance found")
        return
    else:
        total_income = 0
        total_expense = 0
        balance = 0
        for i in transaction:
            parts = i.split(",")
            if parts[0] == "Income":
                total_income += int(parts[2])
                balance += int(parts[2])
            if parts[0] == "Expense":
                total_expense += int(parts[2])
                balance -= int(parts[2])
    print(f"Your total income: {total_income}")
    print(f"Your total expenses: {total_expense}")
    print(f"This is your current balance: {balance}\n")
    return


def delete_transaction():
    if not transaction:
        print("There are no tasks to delete\n\n")
        return
    for i, t in enumerate(transaction, 1):
        print(f"{i}. {t}")
    try:
        delete_num = int(input("Please choose a transaction to delete\n"))
        if delete_num < 1 or delete_num > len(transaction):
            print("transaction number out of range.\n")
            return
        transaction.pop(delete_num - 1)
        print("Transaction was deleted.\n")
    except ValueError:
        print("Please enter a valid transaction number!\n")
        return


def load_balance():
    try:
        with open("balance.csv", "r") as file:
            transaction.clear()
            lines = file.readlines()
            for line in lines:
                transaction.append(line.strip())
    except FileNotFoundError:
        pass


def save_balance():
    with open("balance.csv", "w") as file:
        for i in transaction:
            file.write(i + "\n")


transaction = []
load_balance()

while True:
    user_option = input(
        "'I' to enter your income\n"
        "'E' to enter an expense\n"
        "'V' to view all transactions\n"
        "'B' to view your balance\n"
        "'D' to delete a transaction.\n"
        "'Q' to quit.\n"
    ).upper()

    if user_option == "I":
        user_income()
        save_balance()
    elif user_option == "E":
        user_expense()
        save_balance()
    elif user_option == "V":
        view_all_transactions()
        save_balance()
    elif user_option == "B":
        user_balance()
        save_balance()
    elif user_option == "D":
        delete_transaction()
        save_balance()
    elif user_option == "Q":
        save_balance()
        quit()
