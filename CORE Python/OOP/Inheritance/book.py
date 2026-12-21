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

    def display(self):
          print(f'Title = {self.title}\t Author = {self.author}\t Price = {self.price}')  

class Novel(Book):
    def __init__(self, title, author, price, genre):
            super().__init__(title, author, price)
            self.genre = genre

    def getGenre(self):
                return self.genre    
    def setGenre(self, nGenre):
                self.genre = nGenre

    def display(self):
           super().display()
           print(f'Genre = {self.genre}\t')

class Textbook(Book):
    def __init__(self, title, author, price, subject):
            super().__init__(title, author, price)
            self.subject = subject

    def getSubject(self):
                return self.subject    
    def setSubject(self, nSubject):
                self.subject = nSubject

    def display(self):
           super().display()
           print(f'Subject = {self.subject}\t')

b1 = Book('Python Programming', 'John Smith', 2999) 
n1 = Novel('Harry Potter', 'J.K Rowling', 599, 'Fantasy')
t1 = Textbook('The Discovery of India', 'Jawaharlal Nehru', 499, 'History')          

b1.display()
n1.display()
t1.display()   
print(b1.title)        
                    
           
                       
             
            
        

        