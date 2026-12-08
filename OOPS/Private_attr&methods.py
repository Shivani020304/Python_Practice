'''
          ------ OOPS-------- 
          |                  |
         Public             Private
    can be access from    cannot access from 
    outside the class    outside from thr class
        
        
    ex. s1.name()          ex. s1.__name()                   
    (outside the class)      (from inside the method or class)

'''            

# class Account():
#     def __init__(self,acc_no,acc_pass):
#         self.acc_no = acc_no
#         self.acc_pass = acc_pass
        
# a1 = Account("12345","abcde")
# print(a1.acc_no , a1.acc_pass)        #public attribute



# class Account():
#     def __init__(self,acc_no,acc_pass):
#         self.acc_no = acc_no
#         self.__acc_pass = acc_pass    #private attribute using (__)
        
        
#     def reset_pass(self):
#         print(f"private attribute { self.__acc_pass}")   #class ke andr hi private attributes access kr sakte h 
        
# a1 = Account("12345","abcde")
# a1.reset_pass()
# print(a1.acc_no , a1.__acc_pass) #yha __acc_pass access nhi hoga 



# class Person():
    
#     def __hello(self):     #private method (__)
#         print("Hello")
    
#     def Welcome (self):
#         self.__hello()

# p1 = Person()
# p1.Welcome()






















