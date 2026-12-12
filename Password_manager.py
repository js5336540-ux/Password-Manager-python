passwords = {}

# Load saved accounts from file
try:

    file = open("passwords.txt", "r")

    for line in file:

        account_name, password = line.strip().split(" : ")

        passwords[account_name] = password

    file.close()

except FileNotFoundError:

    pass


while True:

    print("\n=== Password Manager ===")
    print("1. Add Account")
    print("2. View Password")
    print("3. View All Accounts")
    print("4. Delete Account")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        account_name = input("Enter Account Name: ")
        password = input("Enter Password: ")

        passwords[account_name] = password

        file = open("passwords.txt", "a")

        file.write(account_name + " : " + password + "\n")

        file.close()

        print("Account Saved Successfully!")

    elif choice == "2":

        account_name = input("Enter Account Name: ")

        if account_name in passwords:

            print("Password =", passwords[account_name])

        else:

            print("Account Not Found!")

    elif choice == "3":

        print("\nAll Accounts:")

        for account in passwords:

            print(account)

    elif choice == "4":

        account_name = input("Enter Account Name to Delete: ")

        if account_name in passwords:

            del passwords[account_name]

            print("Account Deleted Successfully!")

        else:

            print("Account Not Found!")

    elif choice == "5":

        print("Goodbye!")
        break

    else:

        print("Invalid Choice!")