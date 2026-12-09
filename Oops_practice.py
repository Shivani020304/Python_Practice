# class Student:
#     def __init__(self,name,age,course):
#         self.name = name
#         self.age = age
#         self.course = course
        
# s1 = Student("Rahul",12,"python")
# print("Student 1:\n""Name:",s1.name)
# print("Age:",s1.age)
# print("Course:",s1.course)


# s2 = Student("Riya",14,"java")
# print("Student 2:\n""Name:",s2.name)
# print("Age:",s2.age)
# print("Course:",s2.course)


# class Employee():
#     def __init__(self,name,salary,department):
#         self.name = name
#         self.salary = salary
#         self.department = department
        
# E1 = Employee("Aman",25000,"IT")
# print(E1.name,E1.salary,E1.department)
    
    
# E2 = Employee("priya",35000,"HR")
# print(E2.name,E2.salary,E2.department)
    
    
# class Mobile():
#     brand = "Samsung"
#     def __init__(self,model,price):
#         self.model = model
#         self.price = price
        
# M1 = Mobile("Galaxy S24",70000)
# print(M1.brand,M1.model,M1.price)

# M2 = Mobile("Galaxy A55",40000)
# print(M2.brand,M2.model,M2.price)

        
# class Mobile():
#     brand = "OnePlus"
#     def __init__(self,model,price):
#         self.model = model
#         self.price = price
        
# M1 = Mobile("Galaxy S24",65000)
# print(M1.brand,M1.model,M1.price)

# M2 = Mobile("Galaxy A55",38000)
# print(M2.brand,M2.model,M2.price)


# class BankAccount():
    
#     def __init__(self,name,balance):
#         self.name = name
#         self.balance = balance
        
#     def deposit(self,amount):
#         self.balance = self.balance+amount
#         print("After Deposit:",self.balance)
        
#     def withdrawal(self,amount):
#         if self.balance>=amount:
#             self.balance = self.balance - amount
#             print("After Withdrawal:",self.balance)

#         else:
#             print("insufficient balance For withdrawal !")
        
# user1 = BankAccount("Rahul",5000)
# print("Account Holder:",user1.name)
# print("Initial Balance:",user1.balance)

# user1.withdrawal(2000)
# user1.withdrawal(7000)
# user1.deposit(1000)
# user1.withdrawal(1000)
