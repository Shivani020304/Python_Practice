    # class Mobile():
#     brand = "OnePlus"    #class Attribute( jo cheze common hoti hai voh class attribute hote h) 
    
    
#     #default constructor(iske andr parameters nhi rehte)
#     def __init__(self,model,price):  #constructor
#         pass
        
#     #Parameterized constructor (iske andr hum parameters ko pass krte hai)
#     def __init__(self,model,price):    #constructor
#         self.model = model      #self.model(instance attribute) bcz hum har object ke liye seperate values denge 
#         self.price = price
        
#     def win(self):               #method hai class ke andr
#         print(f"Congratulations for Winning our {Mobile.brand} phone !!")
        

# M1 = Mobile("Galaxy S24",65000)        # jiske sath hamari values/parameters match hogi vhi method chalegi bs dusri nhi chalegi 
# M1.win()
# print(M1.brand,M1.model,M1.price)

# M2 = Mobile("Galaxy A55",38000)
# M2.win()
# print(M2.brand,M2.model,M2.price)



'''
          ------ class-------- 
          |                  |
         data             methods
    (attributes)         (functions)(jo function class ke andr rehte h unhe methods kehte h)
          |                   |
          |                   |
      Properties          work kese krti h
          |                   |               
          |                   |
        car(color)          car ki speed kese badhegi
       car(mylage)          break kese lagega 
    car(speed kitni h)      chalu kese hogi    
 '''
 
 
# class Student():
#     def __init__(self,name,m1,m2,m3):
#         self.name = name
#         self.m1 = m1
#         self.m2 = m2
#         self.m3 = m3
        
#     def Average(self):
#         avg = (self.m1 + self.m2 + self.m3)/3
#         print(f"Average of 3 subject is: {avg}")
        
    
# a = Student("Rahul",50,60,80)
# print(a.name,a.m1,a.m2,a.m3)
# a.Average()

#hello
