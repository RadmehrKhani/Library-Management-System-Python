import json
from book import Book
from member import Member

class Library:
    def __init__(self):
        self.books = []

        class Member:
            def __init__(self, name, member_id):
                self.name = name
                self.member_id = member_id
                self.borrowed_books = []

            def borrow_book(self, book):
                if book.borrow():
                    self.borrowed_books.append(book)
                    return True
                return False

            def show_borrowed_books(self):
                if not self.borrowed_books:
                    print("you have not borrowed any books yet ! ")
                    return
                for book in self.borrowed_books:
                    print(book.title)

            def return_book(self, book):
                if book in self.borrowed_books:
                    if book.return_book():
                        self.borrowed_books.remove(book)
                        return True
                print("the book wasnt borrowed at all !")
                return False

            def to_dict(self):
                return {
                    "name": self.name,
                    "member_id": self.member_id,
                    "borrowed_books": [book.isbn for book in self.borrowed_books]
                }

            @classmethod
            def from_dict(cls, data, books):
                if not isinstance(data, dict):
                    print("Member data should be a dictionary!")
                    return None
                try:
                    if not isinstance(data["name"], str):
                        print("name should be a string!")
                        return None
                    if not isinstance(data["member_id"], int) or isinstance(data["member_id"], bool):
                        print("member id should be an integer!")
                        return None
                    if not isinstance(data["borrowed_books"], list):
                        print("borrowed books should be a list!")
                        return None
                    for isbn in data["borrowed_books"]:
                        if not isinstance(isbn, str):
                            print("ISBN should be a string!")
                            return None

                    member = cls(
                        data["name"],
                        data["member_id"]
                    )
                    for isbn in data["borrowed_books"]:
                        found = False
                        for book in books:
                            if isbn == book.isbn:
                                found = True
                                if not book.is_available:
                                    if book not in member.borrowed_books:
                                        member.borrowed_books.append(book)
                                    else:
                                        print("this book already exist! ")
                                else:
                                    print(f"Warning: Book {isbn} is available!")
                                break
                        if not found:
                            print(f"Warning: Book {isbn} was not found!")
                    return member
                except KeyError:
                    print("There was a key error in dictionary!")
                    return None

        self.members = []

    def add_book(self, book):
        for old_book in self.books:
            if old_book.isbn == book.isbn:
                print("book isbn already exist !")
                return False
        self.books.append(book)
        return True

    def register_member(self, member):
        for old_member in self.members:
            if old_member.member_id == member.member_id:
                print("member id already exists !")
                return False
        self.members.append(member)
        return True

    def show_books(self):
        if not self.books:
            print("there is no books in library rn ! ")
            return
        for book in self.books:
            book.show_info()
            print("Available:", book.is_available)

    def borrow_book(self, member_id, isbn):
        book_name = None
        member_name = None
        for book in self.books:
            if book.isbn == isbn:
                print("book founded !")
                book_name = book
                break
        for member in self.members:
            if member.member_id == member_id:
                print("member founded !")
                member_name = member
                break
        if book_name is None:
            print("Book not found!")
            return False
        if member_name is None:
            print("Member not found!")
            return False
        return member_name.borrow_book(book_name)

    def return_book(self, member_id, isbn):
        book_name = None
        member_name = None
        for book in self.books:
            if book.isbn == isbn:
                print("book founded !")
                book_name = book
                break
        for member in self.members:
            if member.member_id == member_id:
                print("member founded !")
                member_name = member
                break
        if book_name is None:
            print("Book not found!")
            return False
        if member_name is None:
            print("Member not found!")
            return False
        return member_name.return_book(book_name)

    def save_books(self):
        books_data = []
        for book in self.books:
            books_data.append(book.to_dict())
        try:
            with open("books.json", "w") as file:
                json.dump(books_data, file, indent=4)
        except PermissionError:
            print("You don't have permission to write this file!")
        except OSError as error:
            print(f"An error occurred while saving: {error}")

    def load_books(self):
        try:
            with open("books.json","r") as file:
                books = json.load(file)
                if not isinstance(books, list):
                    print("Invalid books file format!")
                    return
            for book_data in books:
                book = Book.from_dict(book_data)
                if book is not None:
                    self.add_book(book)
        except FileNotFoundError:
            print("no books found. starting with a empty library !")
        except json.JSONDecodeError:
            print("The books file is corrupted or empty!")

    def save_members(self):
        saved_members = []
        for member in self.members:
            saved_members.append(member.to_dict())
        try:
            with open("members.json", "w") as file:
                json.dump(saved_members, file, indent=4)
        except PermissionError:
            print("You don't have permission to write this file!")
        except OSError as error:
            print(f"An error occurred while saving: {error}")
    def load_members(self):
        try:
            with open("members.json", "r") as file:
                members = json.load(file)
                if not isinstance(members, list):
                    print("Invalid members file format!")
                    return
            for member_data in members:
                member = Member.from_dict(member_data, self.books)
                if member is None:
                    continue
                for new_book in member.borrowed_books[:]:
                    for old_member in self.members:
                        for old_book in old_member.borrowed_books:
                            if old_book.isbn == new_book.isbn:
                                print(
                                    f"Warning: Book {new_book.isbn} "
                                    f"is already borrowed by {old_member.name}!"
                                )
                                member.borrowed_books.remove(new_book)
                                break
                        else:
                            continue
                        break
                self.register_member(member)
            self.save_members()
        except FileNotFoundError:
            print("No members found. Starting with an empty member list!")
        except json.JSONDecodeError:
            print("The members file is corrupted or empty!")
