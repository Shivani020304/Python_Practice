# #1
# d = {
#     "billi": "cat",
#     "kutta":"dog",
#     "hathi":"elephant",
#     "chuha":"rat",
#     "chipkali":"lizard" 
# }

# word = input("enter word which you want meaning: ")
# print(d[word])


#2
# s = set()
# n = input("enter number: ")
# s.add(int(n))
# n = input("enter number: ")
# s.add(int(n))
# n = input("enter number: ")
# s.add(int(n))
# n = input("enter number: ")
# s.add(int(n))
# n = input("enter number: ")
# s.add(int(n))
# n = input("enter number: ")
# s.add(int(n))
# n = input("enter number: ")
# s.add(int(n))
# n = input("enter number: ")
# s.add(int(n))
# print(s)


# #3

# s = set()
# s.add(18)
# s.add("18")
# print(s)


#4
# s = set()
# s.add(20)
# s.add(20.0)      #python ye check krta h agr value decimal lgne pr same h toh usko data type se fark nhi pdega 
# s.add("20")
# print(len(s))


#5
s = {}
print(type(s))     #dictionary

#6
d = {}
name = input("enter your name: ")
lang = input("enter your language: ")
d.update({name:lang})

name = input("enter your name: ")
lang = input("enter your language: ")
d.update({name:lang})

name = input("enter your name: ")
lang = input("enter your language: ")
d.update({name:lang})

name = input("enter your name: ")
lang = input("enter your language: ")
d.update({name:lang})

print(d)

