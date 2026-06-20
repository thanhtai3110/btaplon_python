from book import Book
from student import Student


class Library:
    def __init__(self):
        self.books = []
        self.students = []

    # ========= BOOK =========
    def add_book(self):
        id = input("Book ID: ")
        title = input("Title: ")
        author = input("Author: ")

        try:
            quantity = int(input("Quantity: "))

            if quantity < 0:
                print("Quantity cannot be negative!")
                return

        except ValueError:
            print("Invalid quantity!")
            return

        self.books.append(Book(id, title, author, quantity))
        print("Add successfully!")

    def view_books(self):
        if not self.books:
            print("Book list is empty!")
            return

        for book in self.books:
            book.show_info()

    def search_book(self, id):
        for book in self.books:
            if book.id == id:
                return book
        return None

    def delete_book(self, id):
        book = self.search_book(id)

        if book:
            self.books.remove(book)
            print("Deleted successfully!")
        else:
            print("Book not found")

    # ========= STUDENT =========
    def add_student(self):
        id = input("Student ID: ")
        name = input("Name: ")
        class_name = input("Class: ")

        self.students.append(Student(id, name, class_name))
        print("Add successfully!")

    def view_students(self):
        if not self.students:
            print("Student list is empty!")
            return

        for student in self.students:
            student.show_info()

    def search_student(self, id):
        for student in self.students:
            if student.id == id:
                return student
        return None

    def delete_student(self, id):
        student = self.search_student(id)

        if student:
            self.students.remove(student)
            print("Deleted successfully!")
        else:
            print("Student not found")

    # ========= BORROW =========
    def borrow_book(self):
        student_id = input("Student ID: ")
        book_id = input("Book ID: ")

        student = self.search_student(student_id)

        if not student:
            print("Student not found")
            return

        book = self.search_book(book_id)

        if not book:
            print("Book not found")
            return

        if book.borrow_book():
            print("Borrow successful!")
        else:
            print("Book out of stock!")

    # ========= RETURN =========
    def return_book(self):
        book_id = input("Book ID: ")

        book = self.search_book(book_id)

        if not book:
            print("Book not found")
            return

        book.return_book()
        print("Return successful!")