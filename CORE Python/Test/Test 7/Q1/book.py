
class Book:
    def __init__(self):
        self.books = {}

    def add_book(self):
        bid = int(input("Enter Book ID: "))
        name = input("Enter Book Name: ")
        price = float(input("Enter Book Price: "))
        author = input("Enter Author Name: ")

        self.books[bid] = {
            "name": name,
            "price": price,
            "author": author
        }

        print("Book Added Successfully")

    def delete_book(self):
        bid = int(input("Enter Book ID to Delete: "))

        if bid in self.books:
            del self.books[bid]
            print("Book Deleted Successfully")
        else:
            print("Book Not Found")

    def display_books(self):
        for bid, details in self.books.items():
            print("Book ID:", bid)
            print("Name:", details["name"])
            print("Price:", details["price"])
            print("Author:", details["author"])

    def search_book(self):
        bid = int(input("Enter Book ID to Search: "))

        if bid in self.books:
            print("Book Details:", self.books[bid])
        else:
            print("Book Not Found")
