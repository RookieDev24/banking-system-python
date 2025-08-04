'''
Create a simple banking system using Python functions that allows users to:
Create an account
Deposit money
Withdraw money
Check balance
View transaction history

'''
x="=="
balance = 0
message = ""


print(x*30)
print("Welcome to Local Bank! Below are available services.")
print(x*30)

print(
"""Press 9 : To Create a new account[Service Unavailable]
\nPress 1: To Deposit Money
\nPress 2: To Withdraw Money
\nPress 3: To Check Balance
\nPress 4: TO View Transaction History
\nPress 5: To exit Menu
""")
print(x*30)



def deposit_money(amount):
    
    global balance
    global message
    balance = balance + amount
    str_amount = str(amount)
    print("Amount Credited Successfully :",str_amount)
    message += "Deposited amount: ₹" + str_amount + "\n"

    check_balance()
    return amount

def withdraw_money(amount):
    global balance
    global messsage
    balance = balance - amount
    str_amount = str(amount)
    print("Amount Withdrawal Successfully :",amount)
    message += "Withdrawal amount:"+ str_amount+ "\n"
    
    check_balance()
    return amount

def check_balance():
    
    print("Available Balance is :",balance)    
    print()
    return balance

def transaction_history():
    global message
    if message == "":
        print("No transaction Yet.")
    else:
        print("Transaction History:\n" + message)

def exit_menu():
    print("Exiting from System, Thank you for trusting Local bank!")

while True:
    amount =0
    choice = int(input("Please Enter a choice from avaialble menu.!"))
    if choice ==1:
        amount =int(input("Enter an amount to deposit:"))
        print()
        if amount >0:
            deposit_money(amount)
            print()
        else:
            print("Amount Should be greater than 10 RS")
            print()
            
    elif choice ==2:
        amount =int(input("Enter an amount to Withdraw:"))
        print()
        if balance < amount:
            print("Insufficient Balance,please deposit money first!")
            check_balance()
            print()
        else:
            withdraw_money(amount)
            
    elif choice==3:
        check_balance()
        print()
        
    elif choice==4:
        transaction_history()
        
        print()
    elif choice==5:
        exit_menu()
        print()
        break
    elif choice==9:
        print("[Service Currently Unavailable]")
        print()
        break
    else:
        print("Please enter correct selection")
        print()
        
        
            
        
    
          

