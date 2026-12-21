import demo1
def demo2():
    print("I am in demo2")
    print(f"Name = {__name__}")

def greet():
    print("Welcome to FBS")
if __name__ == "__main__":
      demo2()
      greet() 
      demo1.demo1()       