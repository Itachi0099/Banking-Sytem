pin = [123, 456, 789]
balance = [50000, 2000, 500]
name = ["name1", "name2", "name3"]

def main():
    while True:
        try:
            pin_input = int(input("Enter PIN: "))
        except ValueError:
            print("Invalid input. Please enter numbers only.")
            continue

        if pin_input in pin:
            pol = pin.index(pin_input)
            while True:
                print("\n1 – Balance Inquiry")
                print("2 – Withdraw")
                print("3 – Deposit")
                print("X – Exit")
                choice = input("Enter your choice: ").strip().upper()

                if choice == 'X':
                    print("Thank you for banking with us!\n")
                    return  # Exit the entire program

                elif choice == '1':
                    print(f"\nHi {name[pol]}.\nYour current balance is {balance[pol]}")

                elif choice == '2':
                    print(f"\nHi {name[pol]}.\nYour current balance is {balance[pol]}")
                    try:
                        withdraw = int(input("Enter amount to withdraw: "))
                        if withdraw <= 0:
                            print("Withdrawal must be a positive number.")
                            continue
                        if withdraw > balance[pol]:
                            print("Not enough balance.")
                        else:
                            balance[pol] -= withdraw
                            print(f"Transaction Successful.\nYour current balance is {balance[pol]}")
                    except ValueError:
                        print("Invalid input. Please enter a number.")

                elif choice == '3':
                    print(f"\nHi {name[pol]}.\nYour current balance is {balance[pol]}")
                    try:
                        deposit = int(input("Enter amount to deposit: "))
                        if deposit <= 0:
                            print("Deposit must be a positive number.")
                            continue
                        balance[pol] += deposit
                        print(f"Transaction Successful.\nYour current balance is {balance[pol]}")
                    except ValueError:
                        print("Invalid input. Please enter a number.")
                else:
                    print("Invalid choice. Please try again.")
        else:
            print("Incorrect PIN. Try again.")

if __name__ == "__main__":
    main()
