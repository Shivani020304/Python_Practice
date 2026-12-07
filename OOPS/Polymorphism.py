
# operator overloading : operator same h bs operator ka meaning change krte h hum apne use ke according 


class Complex:
    def __init__(self,real,img):
        self.real = real
        self.img = img
    
    def show_num(self):
        print(self.real,"i +",self.img,"j")
        
    def __add__(num1,num2):                   # Dunder function (__add__) add ke aas pass __ lagakr
        new_real = num1.real + num2.real        # dunder function banaya jata h 
        new_img = num1.img + num2.img   
        return Complex(new_real,new_img)
    
    def __sub__(num1,num2):                   # Dunder function (__add__) add ke aas pass __ lagakr
            new_real = num1.real - num2.real        # dunder function banaya jata h 
            new_img = num1.img - num2.img   
            return Complex(new_real,new_img)
    
c1 = Complex(1,3)
c1.show_num()

c2 = Complex(2,6)
c2.show_num()

c3 = c1 + c2         # ye operation complex number pr hona possible ho gya 
c3.show_num()

c3 = c1 - c2         # ye operation complex number pr hona possible ho gya 
c3.show_num()