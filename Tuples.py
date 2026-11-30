a= (1,"circle",False,4,"rohan","friend",33.33,"apple","rohan")
# print(type(a))
# print(a)
# a[0]=7             # tuple are immutable in nature
# print(a)

c = a.count("rohan")
print(c)                      #count

print(a.index("friend"))          #index


x = (1,2,3)
y = (4,5,6)
z = x+y            #concatinate 
print(z)         


xyz = z*5
print(xyz)

print(len(xyz))