class atm:
    def __init__(self):
        self.balance=''
        self.pin=0
        self.menu()

    def menu(self):
        user_input = int(input("""
        Hi how can I help you?
        1. Press 1 to create pin
        2. Press 2 to change pin
        3. Press 3 to check balance
        4. Press 4 to withdraw
        5. anythis else to exit
        """))

        if user_input==1:
            #create pin
            self.create_pin()
        elif user_input==2:
            #change pin
            self.change_pin()
        elif user_input==3:
            #check balance
            self.check_balance()
        elif user_input==4:
            #withdraw
            self.withdraw()
        else:
            exit()

    def create_pin(self):
        user_pin = int(input("enter your pin: "))
        self.pin = user_pin
        user_balance = int(input("enter your balance: "))
        self.balance = user_balance
        self.menu()

    
    def change_pin(self):
        check = int(input("enter your current pin: "))
        if(check==self.pin):
            new_pin = int(input("enter your new pin: "))
            self.pin = new_pin
        else:
            print("cannot change pin!!")
        self.menu()

    def check_balance(self):
        check = int(input("enter your pin: "))
        if(check==self.pin):
            print("you balance: ",self.balance)
        else:
            print("cannot show balance!!")
        self.menu()

    def withdraw(self):
        check = int(input("enter your pin: "))
        if(check==self.pin):
            amount= int(input("enter amount to withdraw: "))
            if(amount>self.balance):
                print("low balance!!")
            else:
                print("Withdraw: ",amount)
                self.balance -= amount
                print("Balance remaining: ",self.balance)
        else:
            print("Wrong pin!!")
        self.menu()


class main:
    obj = atm()