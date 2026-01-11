class Student_database:
    __Student=[]

    @classmethod
    def add_student(cls,student):
        Student_database.__Student.append(student)
    
    @classmethod
    def views(cls):
        return Student_database.__Student
    
    @classmethod
    def check(cls,id):
        alls=Student_database.__Student
        for s in alls:
            if s.get_id()==id:
                return s
            else:
                return None



class Student:
    def __init__(self,name,id,department,enroll=False):
        self.__name=name
        self.__id=id
        self.__department=department
        self.__enroll=enroll
        Student_database.add_student(self)
    
    def details(self):
        print(f'Name - {self.__name} , ID - {self.__id} , Department - {self.__department} , Enroll - {self.__enroll}')
    
    def get_id(self):
        return self.__id
    def enroll(self):
        if self.__enroll:
            print("Already Added")
        else:
            self.__enroll=True
            print("Done")
    def drop(self):
        if self.__enroll:
            self.__enroll=False
            print("Done")
            
        else:
            print("Already not Enroll")



Student("shagormukthakim",1,"cis")
Student("uzzal ahammed",1,"cis",True)
Student("rony ",1,"cis")


def menu():
    while True:
        print("Student Management System ")
        print("Enter 1 for View Student")
        print("Enter 2 for Enroll Student")
        print("Enter 3 for Drop Student")
        print("Enter 4 for Exit")
        choice=int(input("Enter Your Choice - "))

        if choice==1:
            all_student=Student_database.views()
            for s in all_student:
              s.details()
    
        elif choice==2:
            e_id=int(input("Enter ID for Enroll - "))
            student=Student_database.check(e_id)
            student.enroll()
        elif choice==3:
            e_id=int(input("Enter ID for Enroll - "))
            student=Student_database.check(e_id)
            student.drop()
        elif choice ==4:
            break
        else:
            print("Invalid")
        


    

        


        
menu()





