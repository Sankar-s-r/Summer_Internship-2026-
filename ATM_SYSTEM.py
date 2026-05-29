#ATM SYSTEM
userAmount = 1000
while True:
    print("Welcome to the ATM System")
    print("1. Check Balance")           
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")
    choice = input("Please select an option: ")
    if choice == '1':
        print(f"Your balance is ${userAmount}")
    elif choice == '2':
        amount = float(input("Enter the amount to deposit: "))
        userAmount = userAmount +  amount
        print(f"You have deposited ${amount}")
    elif choice == '3':
        amount = float(input("Enter the amount to withdraw: "))
        if amount <= userAmount:
            userAmount -= amount
            print(f"You have withdrawn ${amount}")
        else:
            print("Insufficient funds.")
    elif choice == '4':
        print("Thank you for using the ATM System. Goodbye!")
        break
    else:
        print("Invalid option. Please try again.")      


