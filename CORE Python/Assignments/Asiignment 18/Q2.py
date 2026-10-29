class Distance:
    def __init__(self, km, m, cm):
        self.km = km
        self.m = m
        self.cm = cm

    def __del__(self):
        print("Object is destroyed.")  

    def __add__(self, other):
        tcm = self.cm + other.cm
        em = tcm // 100
        tcm = tcm % 100
        tm = self.m + other.m + em
        ekm = tm // 1000
        tm = tm % 1000
        tkm = self.km + other.km + ekm
        return Distance(tkm, tm, tcm) 

    def __sub__(self, other):
        tcm = self.cm - other.cm
        em = tcm // 100
        tcm = tcm % 100
        tm = self.m - other.m
        ekm = tm // 100
        tm = tm % 100
        tkm = self.km - other.km  
        return Distance(tkm, tm, tcm) 
        
            
            
    def __str__(self):
        return f'{self.km} : {self.m} : {self.cm}'

d1 = Distance(10, 5, 3)
d2 = Distance(4, 2, 2)
print(d1 + d2) 
print(d1 - d2)   

    