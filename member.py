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
