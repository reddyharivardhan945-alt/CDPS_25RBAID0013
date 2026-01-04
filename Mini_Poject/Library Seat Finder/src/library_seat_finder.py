class LibrarySeatFinder:
    def __init__(self, total_seats):
        self.total_seats = total_seats
        self.seats = {i: "Available" for i in range(1, total_seats + 1)}

    def display_seats(self):
        print("\n--- Library Seat Status ---")
        for seat, status in self.seats.items():
            print(f"Seat {seat}: {status}")
        print("---------------------------\n")

    def find_available_seats(self):
        return [seat for seat, status in self.seats.items() if status == "Available"]

    def reserve_seat(self, seat_number, student_name):
        if seat_number not in self.seats:
            print("❌ Invalid seat number.")
            return False
        if self.seats[seat_number] != "Available":
            print(f"❌ Seat {seat_number} is already reserved.")
            return False

        self.seats[seat_number] = f"Reserved by {student_name}"
        print(f"✅ Seat {seat_number} successfully reserved for {student_name}.")
        return True

    def cancel_reservation(self, seat_number):
        if seat_number not in self.seats:
            print("❌ Invalid seat number.")
            return False
        if self.seats[seat_number] == "Available":
            print(f"❌ Seat {seat_number} is not reserved.")
            return False

        self.seats[seat_number] = "Available"
        print(f"✅ Reservation for Seat {seat_number} has been cancelled.")
        return True
