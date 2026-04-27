from Pin_authentication import Pin_authentication
from Check_balance import Check_balance
from Deposit import Deposit
from Withdraw import Withdraw




def Atm_Management():
    print("Hello There")
    print("Welcome To Our Atm Management System")
    while True:

        print("\n1. Pin Authenticatione✅")
        print("\n2. Check Balance")
        print("\n3. Deposit Money")
        print("\n4. Withdraw Money")
        print("\n5. Exit❌")

       
        choice=int(input("Enter your choice :"))

        if choice==1: Pin_authentication()
        elif choice==2: Check_balance()
        elif choice==3: Deposit()
        elif choice==4: Withdraw()
        elif choice==5:
            print("Thank You For Using  Atm Machine.")
            break
        else:
            print("Invalid Choice")
        
Atm_Management()  

                 

        

  