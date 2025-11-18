import time
class bank:
    def __init__(self):
        self.balance=0
        self.pin='123456'
        self.d={}
    def pin_check(self):
        t=input("Enter your pin: ")
        if self.pin==t:
            return True
        return False
    def check_balance(self):
        return self.balance
    def deposit(self,amount):
            if amount>0:
                self.balance+=amount
                self.d[time.ctime()]={'operation':'Deposit','amt':amount,'balance':self.balance}
                return 'Amount deposited sucessfully'
            return 'Enter valid Amount'      
    def withdraw(self,amount):
            if amount<=0:
                return "Enter Valid Amount"
            if self.balance>=amount:
                self.balance-=amount
                self.d[time.ctime()]={'operation':'WithDraw','amt':amount,'balance':self.balance}
                return "Withdraw Successfully"
            return 'Insufficient Funds'
    def change_pin(self):
        pin=input("Enter pin: ")
        confirm_pin=input("ReEnter your pin: ")
        if pin==confirm_pin:
            self.pin=pin
            return "pin changed Successfully"
        return "pin not matching"
    def transaction_history(self):
        return self.d
b=bank()
print("="*40)
print("        ._.Welcome to our ATM._.        ")
print("="*40)
if b.pin_check():
    while True:
        print()
        print("1. Check Balance")
        print("2. Deposit amount")
        print("3. Withdraw amount")
        print("4. Change Pin")
        print("5. Transaction history")
        print("6. Exit")
        print('-'*40)
        choice=input("please select your operation: ")
        print('-'*40)
        print()
        if choice=='1':
            print("Balance: ",b.check_balance())
            print('-'*25)
        elif choice=='2':
            try:
                amount=int(input("Enter amount to deposit: "))
                print(b.deposit(amount))
            except:
                print("Enter a number only")
                continue
            print('-'*25)
        elif choice=='3':
            try:
                amount= int(input("Enter amount to Withdraw: "))
                print(b.withdraw(amount))
            except:
                print("Enter a number only")
                continue
            print('-'*25)
        elif choice=='4':
            print(b.change_pin())
            print('-'*25)
        elif choice=='5':
            th=b.transaction_history()
            if not th:
                print("No Transaction yet")
                print('-'*25)
            else:
                for i,j in th.items():
                    print('-'*25)  
                    print(f'Date and time :{i}')
                    print(f"Operation     :{j['operation']}")
                    print(f"Amount        :{j['amt']}")
                    print(f"Balance       :{j['balance']}")
                    print('-'*25)
            
        elif choice=='6':
            print("Please remove your card...")
            time.sleep(1)
            print("Thank you for using our ATM.")
            print("Exiting")
            break
        else:
            print("Enter Valid Option")
        print('-'*25)
else:
    print("Invalid Pin")
