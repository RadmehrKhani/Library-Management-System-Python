class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.__is_available = True

    @property
    def is_available(self):
        return self.__is_available

    def show_info(self):
        print(f"the book name is {self.title} and the auther is {self.author} and the isbn is {self.isbn}")

    def borrow(self):
        if self.__is_available :
            print("you have borrowed the book succesfully ! hf")
            self.__is_available = False
            return True
        else:
            print("the book is already borrowed :( try again later")
            return False

    def return_book(self):
        if not self.__is_available:
            self.__is_available = True
            print("Book returned successfully!")
            return True
        else:
            print("This book was not borrowed!")
            return False

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "is_available": self.is_available
        }

    @classmethod
    def from_dict(cls, data):
        if not isinstance(data, dict):
            print("Book data should be a dictionary!")
            return None
        try:
            if not isinstance(data["title"], str):
                print("Invalid title!")
                return None
            if not isinstance(data["author"], str):
                print("Invalid author!")
                return None
            if not isinstance(data["isbn"], str):
                print("Invalid ISBN!")
                return None
            available = data.get("is_available", True)
            if not isinstance(available, bool):
                print("Invalid availability value!")
                return None
            book = cls(
                data["title"],
                data["author"],
                data["isbn"]
            )
            book.__is_available = available
            return book
        except KeyError:
            print("The required key was not found!")
            return None
