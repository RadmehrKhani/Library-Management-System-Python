from book import Book
from member import Member
from library import Library


def get_member_id():
    while True:
        try:
            member_id = int(input("pls enter the member id :"))
            return member_id
        except ValueError:
            print("pls enter a number next time !")


def get_isbn():
    while True:
        isbn = input("pls enter the isbn :").strip()
        if not isbn:
            print("pls enter the isbn the field cannot be empty !")
        else:
            return isbn

def main():
    library = Library()
    library.load_books()
    library.load_members()

    while True:
        print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
        print("1. Show all books")
        print("2. Add a book")
        print("3. Register a member")
        print("4. Borrow a book")
        print("5. Return a book")
        print("6. Show borrowed books")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            library.show_books()
            input("\nPress Enter to return to the main menu...")

        elif choice == "2":
            title = input("pls enter the book title : ")
            author = input("pls enter the book author : ")
            isbn = get_isbn()
            book = Book(title,author,isbn)
            result = library.add_book(book)
            if result:
                print("Book added successfully!")
                library.save_books()
            input("\nPress Enter to return to the main menu...")

        elif choice == "3":

            name = input("Enter member name: ")
            member_id = get_member_id()
            member = Member(name,member_id)
            result =library.register_member(member)
            if result:
                print("Member registered successfully!")
                library.save_members()
            input("\nPress Enter to return to the main menu...")

        elif choice == "4":
            member_id = get_member_id()
            isbn = get_isbn()
            success = library.borrow_book(member_id, isbn)
            if success:
                library.save_books()
                library.save_members()
            input("\nPress Enter to return to the main menu...")

        elif choice == "5":
            member_id = get_member_id()
            isbn = get_isbn()
            success = library.return_book(member_id, isbn)
            if success:
                library.save_books()
                library.save_members()
            input("\nPress Enter to return to the main menu...")

        elif choice == "6":
            mem = None
            member_id = get_member_id()
            for member in library.members:
                if member.member_id == member_id:
                    mem = member
                    break
            if mem is None:
                print("member not founded! ")
                input("\nPress Enter to return to the main menu...")
            else:
                mem.show_borrowed_books()
                input("\nPress Enter to return to the main menu...")

        elif choice == "7":
            print("Goodbye!")
            input("\nPress Enter to return to end...")
            break

        else:
            print("Invalid choice!")
            input("\nPress Enter to return to the main menu...")

if __name__ == "__main__":
    main()