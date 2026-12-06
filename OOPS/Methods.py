'''
   ---------   Methods ---------
   |              |
   |              |
   |              |
instance        static
methods         methods
                
"self"       "@staticmethod"
              (decurator)





'''
#  Static methods :  jab hume self ka use kre bina methods banana ho tb hum static methods ka use krte h  

 
class Student():    #class
    
    
    @staticmethod         #decurator: decurator ke use se hi static method banti h 
    def College(clg):      # Static method
        print (clg)
        print("Btech(CSE) \"Section A\" ")
        
        
    def __init__(self,name,m1,m2,m3):       
        self.name = name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3
        
    def Average(self):        #instance method with self parameter
        avg = (self.m1 + self.m2 + self.m3)//3
        print(self.name,self.m1,self.m2,self.m3)
        print(f"Average of 3 subject is: {avg}")
    
a = Student("Rahul",50,60,80)
a.College("LNCT University")
a.Average()

b = Student("sunita",67,35,47)
b.College("LNCT University")
b.Average()
