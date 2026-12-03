# f = open("file.txt","r")
# data = f.read()
# print(data)                  #bani hui file ka text ko read krta h 
# f.close()


# text = "this is a string"

# f = open("myfile.txt","w")       #new file ko create krkr usme text likhta h 
# f.write(text)
# f.close()


# f = open("file.txt")
# file = f.readlines()
# print(file,type(file))          # saari lines ko ek baar me read krke list ke form me lines deta h
# f.close()


# f = open("file.txt")
# file = f.readline()
# print(file,type(file))

# line2  = f.readline()
# print(line2,type(line2))

# f.close()



str = "Hey! this is for append operation"
z = open ("file.txt","a")             # append mode file ke end me add krne ke liye use hota h ye mode 
z.write(str)
z.close()                                    


#rb mode hota h ek jo binary me read krne ke liye use hota hai 
#rt mode text mode me read krne ke liye use hota hai 






f = open("file.txt")
print(f.read())          #close krne ki zarurat padti h 
f.close()

#the same can be written using "with statement" like this :

with open("file.txt") as f:
    print(f.read())          # aapko file close krne ki zarurat nhi h 
