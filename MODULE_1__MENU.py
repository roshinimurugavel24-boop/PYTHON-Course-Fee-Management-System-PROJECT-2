#MODULE - 1 . MENU FILE
def menu():
    print("****************************************** COURSE FEE MANAGEMENT ******************************************")

    print("1.REGISTER STUDENT")
    print("2.MAKE PAYMENT")
    print("3.CALCULATE PENDING FEE")
    print("4.GENERATE FEE RECEIPT")
    print("5.DISPLAY STUDENT WITH PENDING FEE")
    print("6.EXIT")
  
    choice = int(input("Enter your choice : "))
    return choice

