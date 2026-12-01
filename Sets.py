s = {1,3,5,8,5,5,"Harry"}      #set me values repeat nhi kr sakte
print(s)              #set order maintain nhi krta / value aage piche kr deta h 



emptySet = set()       #don't use {} for empty set
print(type(emptySet))          #this will create empty set 

#methods

s.add(7846)            #add
print(s)
# s.clear()            #clear
# print(s)

s.remove(3)       #remove
print(s)


s1 = {4,7,0,2,8,5}
s2 = {7,5,2,8}
print(s1.union(s2))          #union
print(s1.intersection(s2))      #intersection
print(s1-s2)

print({2,7}.issubset(s1))          #issubset

print(s1.issuperset(s2))      #issuperset(s1 ke andr s2 ke sare elements h ya nhi )