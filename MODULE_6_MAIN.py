# this is the main module , which is base for every other module 
# and here where we are gonna call every functions
from MODULE_1__MENU import *
from MODULE_5 import *

def main():
    while True:
        choice = menu()
        if choice == 1:
         print("choosen")
         obj.register_student()
        elif choice == 2:
            obj.make_payment()
        elif choice == 3:
           obj.calculate_pending_fee()
        elif choice == 4:
            obj.generate_receipt()
        elif choice == 5:
            obj.display_pending_student()
        elif choice == 6:
            print("thank you ")
            break
            
        else :
            print("Invalid choice")
            break

if __name__ == "__main__":
    main()
