class Student():
    def __init__(self,name,m1,m2,m3):
        self.name = name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3
    
    @property    
    def percentage(self):
        return print((self.m1 + self. m2 + self.m3)/3)
        
    
a = Student("Rahul",50,60,80)
print(a.name,a.m1,a.m2,a.m3)
a.percentage
a.m1=90
a.percentage
