from BankManager import BankManager

def main():
    bank = BankManager()
    userLog = False
    adminLog = False
    
    user = None
    admin = None

    print("Bank Management System")

    while True:
        if not (userLog or adminLog):
            print("Enter User or Admin to Login:")

        role = input().strip()

        if role.lower() == "user":
            userLog = True
            print("role user selected")
        elif role.lower() == "admin":
            adminLog = True
            print("role admin selected")
        else:
            if not (userLog or adminLog):
                print("Enter Correct Role")
            continue
            

        while userLog:
            try:
                if user is None:
                    print("1.LOGIN")
                    print("2.SIGN UP")
                    print("3.EXIT")

                    option = int(input())

                    if option == 1:
                        accNum = int(input("ENTER ACCOUNT NUMBER:"))
                        pin = int(input("ENTER SECRET PIN:"))
                        user = bank.login(accNum,pin)

                        if user:
                            print("Logged in us", user.userName)
                        else:
                            print("Invalid credentials")
        
                    elif option == 2:
                         name = input("Enter name: ")
                         pin = int(input("Enter pin: "))
                         bal = float(input("Enter initial balance: "))
                         print(bank.createAccount(name,pin,bal))
                         user = None
                         continue

                    elif option == 3:
                        userLog = False
                        adminLog = False


                else:
                    print("1.Deposit")
                    print("2.Withdraw")
                    print("3.View Balance")
                    print("4.Exit")

                    choice = int(input())

                    if choice == 1:
                        amount = int(input("Enter amount"))
                        bank.deposit(user.accNo, amount)
                        print(f"Current balance : {user.accDetails.balance}\n")

                    elif choice == 2:
                        amount = float(input("Enter amount : "))
                        bank.withdraw(user.accNo, amount)
                        print(f"Account balance : {user.accDetails.balance}")

                    elif choice == 3:
                        print(f"Account balance : {user.accDetails.balance}")


                    elif choice == 4:
                        user = None
                        adminLog = False
                        userLog = False

                
                             
                            
            except ValueError:
                print("Invalid input")


        while adminLog:
            try:
                if admin:
                    print("1.View Accounts")
                    print("2.Delete Account")
                    print("3.Exit")

                    option = int(input())

                    if option == 1:
                        bank.showAccounts()


                    elif option == 2:
                        acc_no = int(input("Enter account number to delete: "))

                        if acc_no in bank.accounts:
                            print(bank.accounts[acc_no])
                            confirm = input("type yes to confirm deletion: ")


                            if confirm.lower() == "yes":
                                del bank.accounts[acc_no]
                                print("Account deleted!\n")
                            else:
                                print("Deletion cancelled\n")


                    elif option == 3:
                     admin_logged = False
                     user_logged = False
                     admin = False
                        
           
                else:
                    key = input("Enter secret key: ")
                    if key == bank.key:
                        print("Admin logged in!\n")
                        admin = True
                    else:
                        print("Incorrect key!\n")
                    
            except ValueError:
                print("Invalid input!")

if __name__ == "__main__":
    main()


