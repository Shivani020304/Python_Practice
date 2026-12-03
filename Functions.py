
# def Avg():         #function defination

#     a = int(input("Enter number: ")) 
#     b = int(input("Enter number: ")) 
#     c = int(input("Enter number: ")) 
    
#     average = (a + b + c)/3
#     print(average)

# Avg()          #function call
 

# def good_day():
    
#     name = input("Enter your name: " )
#     print("Good AfterNoon",name)
#     print("Good Day !")
    
# good_day()

#function with arguments:

# def greet(name, ending):
#     print("Good Day !",name)
#     print(ending)
#     return "Done"      #return value -----|
#                                     #     |
# a = greet("hariom","Thankyou")      #function koi value lekr jayega jo iss "a" variable me jayegi
# print(a)


# Recursion

#factorial(n) = n* factorial(n-1)

def factorial(n):
    if(n==1 or n==0):
        return 1
    return n * factorial(n-1)

n = int(input("Enter an number: "))
print(f"factorial of the number is",factorial(n))
