balance = 1000

while True:

    print("\n===== Bank Management System =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # Check Balance
    if choice == "1":

        print("Your balance is:", balance)

    # Deposit
    elif choice == "2":

        money = int(input("Enter amount to deposit: "))

        balance = balance + money

        print("Money deposited successfully!")
        print("New balance:", balance)

    # Withdraw
    elif choice == "3":

        money = int(input("Enter amount to withdraw: "))

        if money <= balance:

            balance = balance - money

            print("Money withdrawn successfully!")
            print("Remaining balance:", balance)

        else:

            print("Insufficient balance!")

    # Exit
    elif choice == "4":

        print("Thank you for using our bank!")
        break

    else:

        print("Invalid choice!")