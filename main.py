from library import Library

library = Library()

while True:
    print("\n========== LIBRARY MANAGEMENT ==========")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Add Student")
    print("6. View Students")
    print("7. Search Student")
    print("8. Delete Student")
    print("9. Borrow Book")
    print("10. Return Book")
    print("0. Exit")

    choice = input("Enter your selection: ")

    match choice:
        case "1":
            library.add_book()

        case "2":
            library.view_books()

        case "3":
            id = input("Book ID: ")
            book = library.search_book(id)

            if book:
                print("Book found:")
                book.show_info()
            else:
                print("Book not found")

        case "4":
            id = input("Book ID: ")
            library.delete_book(id)

        case "5":
            library.add_student()

        case "6":
            library.view_students()

        case "7":
            id = input("Student ID: ")
            student = library.search_student(id)

            if student:
                print("Student found:")
                student.show_info()
            else:
                print("Student not found")

        case "8":
            id = input("Student ID: ")
            library.delete_student(id)

        case "9":
            library.borrow_book()

        case "10":
            library.return_book()

        case "0":
            print("Goodbye!")
            break

        case _:
            print("Invalid selection!")