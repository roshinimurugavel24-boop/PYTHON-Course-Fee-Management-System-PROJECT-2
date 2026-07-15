#STUDENT AND COURSE DETAILS MANAGEMENT

class student:
    def __init__(self):
        self.student_ID = ""
        self.student_name = ""
        self.age = 0
        self.contact_no = ""
        self.city = ""
        self.address = ""
        self.selected_course = ""
    def get_student_details(self):
        self.student_ID = input("Enter student ID : ")
        self.student_name = input("Enter student name : ")
        self.age = int(input("Enter your Age : "))
        self.contact_no = input("Enter your contact number : ")
        self.city = input("Enter your city name : ")
        self.address = input("Enter Your address : ")
        
    def display_details(self):
        print("Student ID : ", self.student_ID)
        print("Student Name : ", self.student_name)
        print("Age : ", self.age)
        print("City :", self.city)
        print("Address :", self.address)
        print("Contact Number : ", self.contact_no)
        print("Selected Course : ", self.selected_course)
        print("*********************************STUDENT DETAILS ARE STORED SUCCESSFULY*********************************")
    def update_details(self):
    
        while True:
         print("*************select the details to be updated*************")
         print("1.student  ID")
         print("2.student name")
         print("3.age")
         print("4.contact number")
         print("5.city")
         print("6.address")
         print("7.exit")
         choose = int(input("ENTER YOUR CHOICE : "))
         if choose == 1:
          self.student_ID = input("Enter student ID : ")
         elif choose==2:
            self.student_name = input("Enter student name : ")
         elif choose==3:
            self.age = int(input("Enter your Age : "))
         elif choose==4:
            self.contact_no = (input("Enter your contact number : "))
         elif choose==5:
            self.city = input("Enter your city name : ")
         elif choose==6:
            self.address = input("Enter Your address : ")
         elif choose==7:
            print("*************Student details are stored successfuly*************")
            self.display_details()
            
            break
         else:
            print("\n************************* NO STUDENT DETAILS IS UPDATED ************************* ")
