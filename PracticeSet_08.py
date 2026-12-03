#01

# def Greatest(a,b,c):
#     if(a>b and a>c):
#         print(f"{a} is greatest")
#     elif(b>a and b>c):
#         print(f"{b} is greatest")
#     else:
#         print(f"{c} is greatest")
 
# a = int(input("Enter number: "))
# b = int(input("Enter number: "))
# c = int(input("Enter number: "))
# Greatest(a,b,c)

#02

# def convert(f):
#     c = 5*(f-32)/9
#     return c

# f = int(input("Enter temperature in F: "))
# print(convert(f))

#03

# print("a")
# print("c", end="")
# print("d", end="")
# print("e", end="")

#04
'''
sum(1) = 1
sum(2) = 1+2
sum(3) = 1+2+3
sum(4) = 1+2+3+4
sum(5) = 1+2+3+4+5
sum(n) = 1+2+3+4+5+ ----- + n-1 + n   sum(n) = sum(n-1) + n

'''

# def sum(n):
#     if n==1:
#         return 1
#     return sum(n-1)+n
    
# n = int(input("Enter number: "))
# print(sum(n))


#05
# def pattern(n):
#     if(n==0):
#         return
#     print("*" * n)
#     pattern(n-1)
    
    
# n=int(input("Enter number: "))
# pattern(n)
        
    
    
#06
def inch_to_cms(inch):
    return inch *2.54
    
inch = int(input("enter inch: "))
print(inch_to_cms(inch))




















        
        