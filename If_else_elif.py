age = int(input("Enter your age: "))
#if statement 1
if(age%2==0):
    print("age is Even")
 #if statement 1 end
    
#if statement 2
if(age>=18):
    print("Adult")
    
elif(age<0):
    print('''You are entered invalid age ...why???
          plz enter valid age''') 

elif(age==0):
    print("0 is not allowed :)")
else:
    print("not Adult")
#if statement 2 end
    
print("End of Program!")
