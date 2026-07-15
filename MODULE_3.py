# MODULE - 3 CONTAILS ALL THE DETAILS REALTED TO COURSE 
class course:
    def __init__(self,course_name,course_duration,course_trainername,course_time, total_fee):
        self.course_name = course_name
        self.course_duration = course_duration
        self.course_trainername = course_trainername
        self.course_time = course_time
        self.total_fee = total_fee
    def display (self):
        print("*************************** COURSE DETAILS ***************************")
        print("Course Name : ", self.course_name)
        print("Course Duration : ", self.course_duration)
        print("Trainer Name :  ",self.course_trainername)
        print("Time : ", self.course_time)
        print("Total fee : ", self.total_fee)
       
    def update_course_details(self):
     update = input("Wanna update?? YES/NO : ")

     if update.upper == "YES":
       while True:
        print("************* Select the details to be updated *************")
        print("1. Trainer")
        print("2. Time")
        print("3. Exit")

        choose = int(input("Enter your choice : "))

        if choose == 1:
            self.course_trainername = input("Enter Trainer Name : ")

        elif choose == 2:
            self.course_time = input("Enter Course Time : ")

        elif choose == 3:
            print("*************************** COURSE DETAILS UPDATED ***************************")
            self.display()
            break

        else:
            print("Invalid Choice")
            
     else:
        return
          
course1 = course("python","1 month","aashiga", "10am to 12pm",7000)
course2 = course("java script","1 month","karthik","12pm to 2pm", 5000)
course3 = course("c++","1 month", "gayathiri","4pm to 6pm",7000)
course4 = course("SQL","1 month","akshaya","2pm to 4pm", 3000)
