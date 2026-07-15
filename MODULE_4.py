# MODULE - 4 CONTAINS ALL THE DETAILS ABOUT PAYMENTS
from MODULE_3 import *
from MODULE_2 import *

class payment:
    def __init__(self,total_fee):
        self.total_fee = total_fee
        self.amount_paid = 0
        self.pending_fee = total_fee
        self.payment_method = ""
    def pay_fee(self):
        print("\n********************PAYMENT**********************\n")
        print("1.full payment")
        print("2.installement payment")
        choice= input("Please Enter Your Payment Method : ")
        if choice == 1 :
            self.payment_method = "payment paid fully"
        elif choice==2:
            self.payment_method = "payment paid through installement"
        else:
            print("invalid Payment method")
            return

        amount= int(input("Please enter you paid Amount : "))
        self.amount_paid += amount
        self.pending_fee = self.calculate_pending()
        return self.pending_fee

    def calculate_pending(self):
        self.pending_fee = self.total_fee - self.amount_paid
        return self.pending_fee
        
    def generate_payment_receipt(self):
        print("\n******************************** PAYMENT RECEIPT ***********************************\n")
        print("Total Fee : ", self.total_fee)
        print("Amount Paid : ", self.amount_paid)
        print("Pending Fee Amount : ", self.pending_fee)
        print("Payment Method : ", self.payment_method)
