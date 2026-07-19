class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")


class Member(Person):
    def __init__(self, member_id, name, age):
        super().__init__(name, age)
        self.member_id = member_id
        self.borrowed_books = []

    def borrow_book(self, isbn):
        self.borrowed_books.append(isbn)

    def return_book(self, isbn):
        if isbn in self.borrowed_books:
            self.borrowed_books.remove(isbn)

    def display_info(self):
        print(f"Member ID : {self.member_id}")
        super().display_info()
        print(f"Borrowed Books : {len(self.borrowed_books)}")


class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self._available = True

    @property
    def available(self):
        return self._available

    @available.setter
    def available(self, status):
        self._available = status

    def display_book(self):
        if self.available:
            status = "Available"
        else:
            status = "Borrowed"
            
        print(f"ISBN: {self.isbn}")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Status: {status}")


class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self):
        print("\n----- Add New Book -----")
        title = input("Enter Book Title: ").strip()
        author = input("Enter Author: ").strip()
        isbn = input("Enter ISBN: ").strip()

        if title == "" or author == "" or isbn == "":
            print("Error: Input cannot be empty.")
            return

        for book in self.books:
            if book.isbn == isbn:
                print("Error: ISBN already exists.")
                return

        new_book = Book(title, author, isbn)
        self.books.append(new_book)
        print("Book added successfully!")

    def register_member(self):
        print("\n----- Register Member -----")
        member_id = input("Enter Member ID: ").strip()
        name = input("Enter Name: ").strip()

        try:
            age = int(input("Enter Age: ").strip())
        except ValueError:
            print("Error: Invalid age input.")
            return

        if age <= 0:
            print("Error: Age must be greater than 0.")
            return

        if member_id == "" or name == "":
            print("Error: Input cannot be empty.")
            return

        for member in self.members:
            if member.member_id == member_id:
                print("Error: Member ID already exists.")
                return

        new_member = Member(member_id, name, age)
        self.members.append(new_member)
        print("Member registered successfully!")

    def borrow_book(self):
        print("\n----- Borrow Book -----")
        member_id = input("Enter Member ID: ").strip()
        isbn = input("Enter Book ISBN: ").strip()

        target_member = None
        for member in self.members:
            if member.member_id == member_id:
                target_member = member
                break
        
        if target_member == None:
            print("Member not found.")
            return

        target_book = None
        for book in self.books:
            if book.isbn == isbn:
                target_book = book
                break

        if target_book == None:
            print("Book not found.")
            return

        if target_book.available == False:
            print("Sorry! This book is currently unavailable.")
            return

        if isbn in target_member.borrowed_books:
            print("Error: You cannot borrow the same book twice.")
            return

        target_book.available = False
        target_member.borrow_book(isbn)
        print("Book borrowed successfully.")

    def return_book(self):
        print("\n----- Return Book -----")
        member_id = input("Enter Member ID: ").strip()
        isbn = input("Enter Book ISBN: ").strip()

        target_member = None
        for member in self.members:
            if member.member_id == member_id:
                target_member = member
                break
        
        if target_member == None:
            print("Member not found.")
            return

        target_book = None
        for book in self.books:
            if book.isbn == isbn:
                target_book = book
                break

        if target_book == None:
            print("Book not found.")
            return

        if isbn not in target_member.borrowed_books:
            print("Error: This member did not borrow this book.")
            return

        target_book.available = True
        target_member.return_book(isbn)
        print("Book returned successfully.")

    def show_books(self):
        print("\n----- BOOK LIST -----")
        if not self.books:
            print("No books available.")
        for book in self.books:
            book.display_book()
            print("")

    def show_members(self):
        print("\n----- MEMBER LIST -----")
        if not self.members:
            print("No members available.")
        for member in self.members:
            member.display_info()
            print("")

    def search_book(self):
        print("\n----- Search Book -----")
        title = input("Enter Book Title: ").strip()
        found = False
        for book in self.books:
            if book.title == title:
                print("Book Found!")
                book.display_book()
                found = True
        if found == False:
            print("Book not found.")


def main():
    library_system = Library()
    
    while True:
        print("\n=========================================")
        print("LIBRARY MANAGEMENT SYSTEM")
        print("=========================================")
        print("1. Add Book")
        print("2. Register Member")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Show All Books")
        print("6. Show All Members")
        print("7. Search Book")
        print("8. Exit")
        
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Error: Invalid menu choice")
            continue

        if choice == 1:
            library_system.add_book()
            input("Press Enter to continue...")
        elif choice == 2:
            library_system.register_member()
            input("Press Enter to continue...")
        elif choice == 3:
            library_system.borrow_book()
            input("Press Enter to continue...")
        elif choice == 4:
            library_system.return_book()
            input("Press Enter to continue...")
        elif choice == 5:
            library_system.show_books()
            input("Press Enter to continue...")
        elif choice == 6:
            library_system.show_members()
            input("Press Enter to continue...")
        elif choice == 7:
            library_system.search_book()
            input("Press Enter to continue...")
        elif choice == 8:
            print("Thank you for using Library Management System.")
            print("Goodbye!")
            break
        else:
            print("Error: Invalid menu choice")

if __name__ == "__main__":
    main()