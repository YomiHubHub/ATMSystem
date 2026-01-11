import datetime

saved_pin = 1001
pin_try = 0
remaining_try = 0
max_try = 3
balance = 0
statement = []
name = []


print("***FUNDSPOINT***")

def Home_page():
    while True:
        print("Please Enter Your Name: ")
        username = input()
        name.append(username)
        print(f"\nWelcome, {username} ")
        
        landing_choice = int(input("\nPress 1 to proceed or press 2 to exit: "))
        if landing_choice == 1:
            return
        elif landing_choice == 2:
            print(f"\nHave a Nice Day {name}\n")
            exit()
                      
        else:
            print("\nInvalid Entry, Please Try Again!\n")


Home_page()


while pin_try<max_try:
    
    pin=int(input("\nEnter Your Four Digit PIN: "))
    
    if pin == saved_pin:
        print("\n****Log in Successful****\n")

        
        while True:
            print("**** MENU ****")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Transaction History")
            print("5. Exit")
            
            choice = int(input("Select Option 1,2,3,4,5: "))
            
            if choice == 1:
                print(f"\nYour remaining balance is {balance}")
                
            elif choice == 2:
                deposit = float(input("\nEnter amount to be deposited: ")) 
                balance+=deposit
                time=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                statement.append((time, f"Credited $R {deposit}"))
                print(f"\n{deposit} has been successfully credited to your account, current balance is {balance}.")
        
            elif choice == 3:
                withdraw = float(input("\nHow much do you want to withdraw?: "))
                if withdraw < balance:
                    balance-=withdraw
                    time=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    statement.append((time, f"Debited $R {withdraw}"))
                    print(f"\n{withdraw} has been successfully debited from your account, current balance is {balance}.")
                else:
                    print(f"\nInvalid Input. \nAvailable Balance is {balance}\n")
                
            elif choice == 4:
                print("\nStatement of Account")
                if not statement:
                    print("\nYou have no transaction yet")
                else:
                    for s in statement:
                        print(f"{s[0]} --- {s[1]}")                    
                    print(f"\nYour remaining Balance is $R{balance}")
                
                
            elif choice == 5:
                print(f"\nThank you for banking with us {name}.\n \nRemove ATM Card\n")
                exit()
                
            else:
                print("\nInvalid Input, Please Try Again")
                break       
    
    else:
        if remaining_try <= max_try-pin_try:
            pin_try+=1
            balance = max_try-pin_try
            print(f"\nInvalid Pin, You have {balance} more attempt")
            if balance == 0:
                print("Account is Blked!!! Contact Customer Service")
