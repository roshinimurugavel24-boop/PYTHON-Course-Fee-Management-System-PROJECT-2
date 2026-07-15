# MODULE - 5 CONTAINS THE REGISTERATION OF THE STUDENT IN THE INSTITUTION
from MODULE_2 import *
from MODULE_4 import payment
from MODULE_3 import *
class institute:
    def __init__(self):
        self.students = []
    def register_student(self):
        obj_details = student()
        obj_details.get_student_details()
        print("*SELECT THE COURSES*\n-----Available Courses-----*")
        print("1.Python")
        print("2.Java script")
        print("3.C++")
        print("4.SQL")

        choice = int(input("Enter Your Choice : "))
        if choice == 1:
             self.selected_course=course1
             self.selected_course.display()
             obj_details.selected_course = self.selected_course.course_name
        elif choice == 2 :
            self.selected_course=course2
            self.selected_course.display()
            obj_details.selected_course = self.selected_course.course_name
        elif choice==3:
            self.selected_course = course3 
            self.selected_course.display()
            obj_details.selected_course = self.selected_course.course_name
        elif choice==4:
            self.selected_course = course4 
            self.selected_course.display()
            obj_details.selected_course = self.selected_course.course_name 

        obj_details.selected_course = self.selected_course.course_name
        obj_pay = payment(self.selected_course.total_fee)
        obj_pay.pay_fee()
        obj_pay.generate_payment_receipt()
        self.students.append((obj_details, self.selected_course, obj_pay))
        print("\nstudent registered successfuly")
    def make_payment(self):

        student_id = input("Enter Student ID : ")

        for student_obj, course_obj, pay_obj in self.students:

            if student_obj.student_ID == student_id:
                pay_obj.pay_fee()
                return

        print("Student Not Found")
    def calculate_pending_fee(self):

        student_id = input("Enter Student ID : ")

        for student_obj, course_obj, pay_obj in self.students:

            if student_obj.student_ID == student_id:
                print("Pending Fee :", pay_obj.calculate_pending())
                return

        print("Student Not Found")
    
    def generate_receipt(self):

        student_id = input("Enter Student ID : ")

        for student_obj, course_obj, pay_obj in self.students:

            if student_obj.student_ID == student_id:

                print("\n******** STUDENT DETAILS ********")
                student_obj.display_details()

                print("\n******** COURSE DETAILS ********")
                course_obj.display()

                pay_obj.generate_payment_receipt()
                return

        print("Student Not Found")

        
    def display_pending_student(self):

        found = False

        for student_obj, course_obj, pay_obj in self.students:

            if pay_obj.pending_fee > 0:

                found = True

                student_obj.display_details()
                course_obj.display()
                pay_obj.generate_payment_receipt()

        if not found:
            print("No Student Has Pending Fee")


obj = institute()