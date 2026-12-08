'''
   ---------   Methods ------------
   |              |               |
   |              |               | 
   |              |               |
instance        static           class 
methods         methods         methods
                
"self"       "@staticmethod"    "@classmethod"
              (decurator)          (decurator)
                                cls parameter


'''
#  Static methods :  jab hume self ka use kre bina methods banana ho tb hum static methods ka use krte h  

 
# class Student():    #class
    
    
#     @staticmethod         #decurator: decurator ke use se hi static method banti h 
#     def College(clg):      # Static method
#         print (clg)
#         print("Btech(CSE) \"Section A\" ")
        
        
#     def __init__(self,name,m1,m2,m3):       
#         self.name = name
#         self.m1 = m1
#         self.m2 = m2
#         self.m3 = m3
        
#     def Average(self):        #instance method with self parameter
#         avg = (self.m1 + self.m2 + self.m3)//3
#         print(self.name,self.m1,self.m2,self.m3)
#         print(f"Average of 3 subject is: {avg}")
    
# a = Student("Rahul",50,60,80)
# a.College("LNCT University")
# a.Average()

# b = Student("sunita",67,35,47)
# b.College("LNCT University")
# b.Average()


# class Account:
    
#     def __init__(self,balance,acc_num):
#         self.balance = balance
#         print(f"Your Account balance is: {self.balance}")
#         self.acc_num = acc_num
#         print(f"Your Account number is: {self.acc_num}")

        
#     def debt(self,Amount):
#         self.balance = self.balance - Amount
#         print(f"Your account balance after debit is: {self.balance}")
    
#     def credit(self,Amount):
#         self.balance = self.balance + Amount
#         print(f"Your account balance after credit is: {self.balance}")
        
    
# a1 = Account(500,1234567890)
# a1.debt(200)
# a1.credit(700)
# a1.debt(1000)
# a1.credit(15000)
# a1.debt(10000)
# a1.credit(50000)

# class methods: jaha pr hame class attributes ka use krna h vaha class method ka use hoga 

# static methods : static methods cannot access or modify class attributes

class Student:
    name  = "ishika"
        
    @classmethod
    def change(cls,name):
        cls.name = name
        print(cls.name)

n = Student()
n.change("raj")
print(Student.name)
