# table = int(input("Enter table: "))
# for i in range(1,11):
#     print(f"{table} * {i} = {table*i}")
    
    
#02
# l = ["harry","rohan","manish","sohan","komal","sachin"]
# for name in l:
#     if name.startswith("s"):
#         print(f"Hello {name} Good Morning!")         #f-string


#04
# n = int(input("Enter number: "))
# for i in range(2,n):
#     if n%i ==0:
#         print("not a Prime number")
#         break
#     else:
#         print("Prime")
#         break

#05
# n=5 
# sum = 0
# i =0
# while i<n+1:                   #while
#     sum = sum + i
#     i+=1
# print(sum)
    
        
# for i in range(1,n+1):          #for
#     sum = sum+i
# print(sum)


#06
# fact =1
# n=5
# for i in range(1,n+1):
#     fact = fact *i
# print(fact)
    
#07
# n=3
# for i in range(1,n+1):            #       *
#     print(" "*(n-i),end=" ")      #      ***
#     print("*"*(2*i-1),end=" ")    #     *****
#     print("")                   

        

#08
# n=5
# for i in range (1,n+1):          # *
#     print("*"*i,end="")          # **
#     print("")                    # ***
#                                  # ****
    

#09
# n=3
# for i in range(1,n+1):
#     if i==1 and i==n:
#         print("* "*n,end="")
#     else:
#         print("*",end="")
#         print(" "*(n-2),end="")
#         print("*",end="")
#     print("")
    
    
#10
n = 5
for i in range(1,11):
    print(f"{n} * {11-i} = {n*(11-i)}")     #1 2 3 4 5 6 7 8 9 10
                                 #   10 9 8 7 6 5 4 3 2 1 
                                     # sum of all is 11 :10+1,9+2
    





















