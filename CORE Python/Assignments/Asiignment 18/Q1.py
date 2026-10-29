class Complex:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def __del__(self):
        print("Object is destroyed.")  

    def __add__(self, other):
        r = self.real + other.real
        i = self.imag + other.imag   
        return Complex(r, i) 

    def __sub__(self, other):
            r = self.real - other.real
            i = self.imag - other.imag   
            return Complex(r, i) 
    
    def __str__(self):
        return f'{self.real} + {self.imag}i'

c1 = Complex(10, 5)
c2 = Complex(4, 2)
print(c1 + c2) 
print(c1 - c2)   

    