# Single inheritance


# Multi-level inheritance

# class Car:                          # parent
#     @staticmethod
#     def start():
#         print("Car started!")
    
#     @staticmethod    
#     def stop():
#         print("Car stopped!")
        
# class Toyota(Car):                     #child
#     def __init__(self,brand):
#         self.brand = brand 
#         print("brand is",brand)       
        
# class Fortuner(Toyota):
#     def __init__(self,type):           #child
#         self.type = type
        
    
# car1 = Fortuner("diesal")
# car1.start()
# car1=Toyota("toyota")


# multiple inheritance : singlr child of multiple parent class

class A:
    varA = "Welcome to class A"

class B:
    varB = "Welcome to class B"
    
class C(A,B):
    varC = "Welcome to class C"
    
var = C()
print(var.varC)
print(var.varA)
print(var.varB)
