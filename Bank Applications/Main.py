
"""
## Creating Tables"""



# accounts_table={account:password}
accounts_table={78901564:89065,78965436:765432,78543210:908765}
# users_table = {account:[amount,Name,email]}
users_table = {78901564:[1000,'Ashwin','ashwinraj1216@gmail.com'],
               78965436:[2000,'Theja','ravi2002@gmail.com'],
               78543210:[3000,'Sai','sai2005@gmail.com']}


# functions
# Login Function
def login(username:int,password:int):
    print("Loginpage")
    # Checking if account number exists
    if username in accounts_table:
        if password == accounts_table[username]:
            print("Login Sucessfull")
            return True
        else:
            print("Invalid Password")
            return False
    else:
        print("User Not Found")
        return False


# Withdrawal Function
def withdrawal(account:int,withdraw_amount:int):
    print("Withdraw Page")
    # Check for account in users table
    if account in users_table:
        amount = users_table[account][0]
        # Checking amount is sufficient or not
        if amount >= withdraw_amount:
            # Updating value in the table
            users_table[account][0] -= withdraw_amount
            print(f'{withdraw_amount} withdrawal sucessfull \
                  current balance is {users_table[account][0]}')
            print()
        else:
            print("Insufficient Balance")
    else:
        print("User Not Found")

# Deposit Function
def deposit(account:int,deposit_amount:int):
    print("Deposit Page")
    amount = users_table[account][0]
        # Checking amount is sufficient or not
    if account in users_table:
        if deposit_amount > 0:
            # Updating value in the table
            users_table[account][0] += deposit_amount
            print(f'{deposit_amount} deposited sucessfull \
                  current balance is {users_table[account][0]}')
        else:
            print("Insufficient Balance")
    else:
        print("User Not Found")

# Transfer Function
def transfer(sender:int,receiver:int,transfer_amount:int):
    # checking accounts in users_table
    if sender in users_table:
        if receiver in users_table:
            amount = users_table[sender][0]
            if amount >= transfer_amount:
                users_table[sender][0] -= transfer_amount
                users_table[receiver][0] += transfer_amount
                print(f'{transfer_amount} Transfer Sucessfull\
                    Current Balance is : {users_table[sender][0]}')
            else:
                print("Insufficient Amount in your account")
        else:
            print("Reciever account not found")
    else:
        ("User Not Found")


# ministatement function
def mini_statement(account:int):
    print("Mini Statement Page")

# Balance Enquiry function
def balanceEnquiry(account:int):
    if account in users_table:
        print(f"Current Balance is:{users_table[account][0]}")
    else:
        print("User Not Found")


# Logout function
def logout():
    print("Logged Out Successfully")
    exit()






# main
if __name__ == "__main__":
    print("Welcome to the Codegnan Bank Application")
    username = int(input("Enter Your Account Number:"))
    password = int(input("Enter Your Password:"))
    login_val = login(username = username,password=password)
    while login_val:
        operations = ("\n 1.Withdraw \n", "2.Deposit \n", "3.Transfer \n",
                      "4.Mini Statement \n", "5.Balance Enquiry \n", "6.Logout \n")
        print(*operations) #*removes () tuple symbol
        choice = int(input("Select your Operation:"))
        if choice == 1:
            amount=int(input("Enter your withdrawal amount:"))
            withdrawal(account= username,withdraw_amount=amount)
        elif choice == 2:
            amount=int(input("Enter your deposit amount:"))
            deposit(account=username,deposit_amount=amount)
        elif choice==3:
            account=int(input("Enter receivers account:"))
            amount=int(input("Enter the transfer amount:"))
            transfer(sender=username,receiver=account,transfer_amount=amount)
        elif choice == 4:
            mini_statement(account=username)
        elif choice == 5:
            balanceEnquiry(account=username)    
        elif choice == 6:
            print("Logged out Successfully")
            exit()
        else:
            print("Select Your option Between 1 to 5")