import math
# class Circle():
#     def __init__(self,radius):
#         self.radius = radius
#         print("Radius of the circle is:",radius)
        
#     def area(self):
#        a_of_c= 3.14 * self.radius**2
#        print("area of the circle is:",a_of_c)
       
#     def perimeter(self):
#        p_of_c = 2 * 3.14 * self.radius
#        print("perimeter of the circle is:",math.floor(p_of_c))
       
# c1 = Circle(5)
# c1.area()
# c1.perimeter()
       
    
# class Employee:
#     def __init__(self, role,dept,salary):
#         self.role = role
#         self.dept = dept
#         self.salary = salary
        
#     def show_details(self):
#         print(f"Role is : {self.role}" )
#         print(f"Department is: {self.dept} ")
#         print(f"salary is: {self.salary}" )
        
# class Engineer(Employee):
#     def __init__(self, name,age):
#         self.name = name
#         self.age = age
#         super().__init__("Engineer","IT","85000")
#         self.show_details()
        
      
# e1 = Employee("software developer","CSE","45000")
# e1.show_details()

# eng1 = Engineer("shivani",22)



# class Order:
#     def __init__(self,item,price):
#         self.item  = item
#         self.price = price
        
#     def __gt__(o1,o2):
#         return o1.price > o2.price     
        
# o1 = Order("chips",35)
# o2 = Order("dairy Milk",100)
# print(o1 < o2)