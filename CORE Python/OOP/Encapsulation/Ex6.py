class Book:
    def __init__(self,title,author,genre):
        self.title = title
        self.author = author
        self.genre = genre

    def getTitle(self):
            return self.title
    def setTitle(self, newtitle):
            self.title = newtitle
        

    def getAuthor(self):
        return self.author
    def setAuthor(self, newauthor):
        self.author = newauthor 

    
    def getGenre(self):
        return self.genre 
    def setGenre(self, newgenre):
        self.genre = newgenre

    def display(self):
        print(f"Title = {self.title}\t Author = {self.author}\t Genre = {self.genre}")  

b1 = Book('The Martian', 'Andy Weir', 'Fiction')
b2 = Book('Dark Matter', 'Black Crouch', 'Thriller') 
print(b1.getAuthor())       
b1.display()
b2.display()
b2.setGenre("Psychological")
b2.display()            