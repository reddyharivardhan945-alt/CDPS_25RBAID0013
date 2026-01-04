from services.library_seat_finder import LibrarySeatFinder
from utils.menu import display_menu


def main():
    library = LibrarySeatFinder(total_seats=10)

    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            library.display_seats()

        elif choice == "2":
            available = library.find_available_seats()
            print("Available seats:", available if available else "None")

        elif choice == "3":
            try:
                seat_number = int(input("Enter seat number to reserve: "))
                student_name = input("Enter student name: ").strip()
                library.reserve_seat(seat_number, student_name)
            except ValueError:
                print("❌ Please enter a valid seat number.")

        elif choice == "4":
            try:
                seat_number = int(input("Enter seat number to cancel: "))
                library.cancel_reservation(seat_number)
            except ValueError:
                print("❌ Please enter a valid seat number.")

        elif choice == "5":
            print("👋 Exiting Library Seat Finder. Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
