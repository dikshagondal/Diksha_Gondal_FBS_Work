from threading import Thread,Lock
from time import sleep
class Bank:
    Balance = 1000
    l = Lock()
    def withdraw(self, amount):
        Bank.l.acquire()
        if Bank.Balance >= amount:
            print(f"Processing withdraw of {amount}")

            old_Balance = Bank.Balance
            sleep(1)
            Bank.Balance = old_Balance - amount
            print(f"Withdraw of {amount} successful")
        else:
            print(f"Insuficient balance for {amount}")
        Bank.l.release()              
b = Bank()
t1 = Thread(target = b.withdraw, args = (700,))     
t2 = Thread(target = b.withdraw, args = (500,))  
t1.start()
t2.start()
t1.join()
t2.join()
print("Final balance:",Bank.Balance)              