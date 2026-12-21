# 1.understad that function is the object of function class.
def demo1():
    print("I am in demo")
print(type(demo1))

#2. we can stored the function in variable.
x = demo1
x()

#3. we can pass function parameter to another function.
def hi():
    print("I am in Hi")

def demo(a):
    print("Print I am in demo")
    a()
#    demo()
demo(hi) 

#4. we can return a function from inside the function.
def outerFun():
    print("I am in Outer Function")
    a = 33
    def innerFun():
        print("I am in inner Function")
        a = innerFun
        return a
    res = outerFun()
    res()

#5. Closure.
def demo(a = 10):
    def innerfunction():
        print(a)
    return innerfunction
res = demo()        
    #print(res)
res()

def decore(x):
    print("I am in decorator")
    def innerFun(*a):
        print("\n Logger Added")
        print("Time Stopped")
    return innerFun

@decore
def login():
    print("Ian in Login")

@decore
def logOut():
    print("Ian in Logout")

@decore 
def add(a, b):
    print(f"Addition = {a + b}")
    res = decore(login)
    res()
    res1 = decore(logOut)
    res1()
login()
logOut()                    