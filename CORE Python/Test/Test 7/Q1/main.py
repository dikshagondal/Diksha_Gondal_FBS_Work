from book import Book

b = Book()

while True:
    print("\n1. Add Book")
    print("2. Delete Book")
    print("3. Display All Books")
    print("4. Search Book")
    print("5. Exit")

    ch = int(input("Enter Your Choice: "))

    if ch == 1:
        b.add_book()

    elif ch == 2:
        b.delete_book()

    elif ch == 3:
        b.display_books()

    elif ch == 4:
        b.search_book()

    elif ch == 5:
        print("Thank You")
        break

    else:
        print("Invalid Choice")
