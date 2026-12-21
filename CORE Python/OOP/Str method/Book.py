class Book:
    def __init__(self, title, author, price):
        self.title= title
        self.author = author
        self.price = price

    def getTitle(self):
        return self.title    
    def setTitle(self, nTitle):
        self.title = nTitle

    def getAuthor(self):
            return self.author   
    def setAuthor(self, nAuthor):
            self.author = nAuthor

    def getPrice(self):
            return self.price    
    def setPrice(self, nPrice):
            self.price = nPrice

    def __str__(self):
          return f'Title = {self.title}\t Author = {self.author}\t Price = {self.price}'  

class Novel(Book):
    def __init__(self, title, author, price, genre):
            super().__init__(title, author, price)
            self.genre = genre

    def getGenre(self):
                return self.genre    
    def setGenre(self, nGenre):
                self.genre = nGenre

    def __str__(self):
           return super().__str__() + f'\t Genre = {self.genre}'
           

class Textbook(Book):
    def __init__(self, title, author, price, subject):
            super().__init__(title, author, price)
            self.subject = subject

    def getSubject(self):
                return self.subject    
    def setSubject(self, nSubject):
                self.subject = nSubject

    def __str__(self):
           return super().__str__() + f'\t Subject = {self.subject}'
b1 = Book('Python Programming', 'John Smith', 2999) 
n1 = Novel('Harry Potter', 'J.K Rowling', 599, 'Fantasy')
t1 = Textbook('The Discovery of India', 'Jawaharlal Nehru', 499, 'History')          
  
print(b1)
print(n1)
print(t1)        
                    
           
                       
             
            
        

        