def add_expense():
    try:
        name = input("Name: ")
        amount = float(input("Amount: "))
        with open("expenses.txt", "a") as file:
            file.write(f"{name},{amount}\n")
            print("Saved!")
    except ValueError:
        print("Not a number!")


def show_expense():
    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                line_list = line.strip().split(",")
                print(f"{line_list[0]}: {line_list[1]}")
    except FileNotFoundError:
        print("No expenses yet.")


def show_total():
    try:
        total = 0
        with open("expenses.txt", "r") as file:
            for line in file:
                line_list = line.strip().split(",")
                total += float(line_list[1])
        print(f"Total: {total:.2f}")
    except FileNotFoundError:
        print("No expenses yet.")


def show_biggest():
    try:
        with open("expenses.txt", "r") as file:
            biggest = 0
            for line in file:
                line_list = line.strip().split(",")
                amount = float(line_list[1])
                if amount > biggest:
                    biggest = amount
        print(f"Biggest: {biggest:.2f}")

    except FileNotFoundError:
        print("No expenses yet.")


print("1. Add expense")
print("2. Show expenses")
print("3. Show total")
print("4. Show biggest")
print("5. Quit")

while True:
    choose = input("Choose: ")
    if choose == "5":
        print("Bye!")
        break
    elif choose == "1":
        add_expense()
    elif choose == "2":
        show_expense()
    elif choose == "3":
        show_total()
    elif choose == "4":
        show_biggest()
    else:
        print("Wrong Choice")
