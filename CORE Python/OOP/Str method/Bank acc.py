class Account:
    def __init__(self, accNo, name, balance):
        self.accNo = accNo
        self.name = name
        self.balance = balance

    def getAccNo(self):
        return self.accNo
    def setAccNo(self,naccNo):
        self.accNo = naccNo

    def getName(self):
        return self.name 
    def setName(self,nName):
        self.name = nName  

    def getBalance(self):
        return self.balance
    def setBalance(self,nBalance):
        self.balance = nBalance

    def __str__(self):
        return f'ACC NO = {self.accNo}\t Name = {self.name}\t Balance = {self.balance}\t' 

class Savings(Account):
    def __init__(self, accNo, name, balance, interest):
        super().__init__(accNo, name, balance)
        self.interest = interest

    def getInterest(self):
        return self.interest  
    def setInterest(self, nInterest):
        self.interest = nInterest

    def __str__(self):
            return super().__str__() + f'\t Interest = {self.interest}' 
    
class Current(Account):
    def __init__(self, accNo, name, balance, overdraft):
        super().__init__(accNo, name, balance)
        self.overdraft = overdraft

    def getOverdraft(self):
        return self.overdraft
    def setOverdraft(self, nOverdraft):
        self.obverdraft = nOverdraft

    def __str__(self):
                return super().__str__() + f'\t Overdraft = {self.overdraft}' 
        
a1 = Account(101, 'Diksha', 10000)
s1 = Savings(123, 'Sakshi', 25000, 6.5)
c1 = Current(124, 'Dipika', 35000, 2500)

print(a1)
print(s1)
print(c1)