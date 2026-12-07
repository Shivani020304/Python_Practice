# # Del keywork: used to delete object and its object properties

# class Student():
#     def __init__(self, name):
#         self.name = name
        
        
# s1 = Student("Rahul")
# print(s1.name)
# del s1.name           # name attribute ko delete krna 
# print(s1.name)

# del s1   #object ko hi delete krna 

# print(s1)





class Car:
    def __init__(self,type):           # parent 
        self.type = type
   
    @staticmethod
    def start():
        print("Car started!")
    
    @staticmethod    
    def stop():
        print("Car stopped!")
        
class Toyota(Car):                 
    def __init__(self,name,type): 
        super().__init__(type)
        self.name = name
        super().start()
  
car1 = Toyota("fortuner","Electric")
print(car1.name)
print(car1.type)
# car1.start()