class Event:
    def __init__(self, event_id, name, seat_ids, price):
        self.event_id = event_id
        self.name = name
        self.seats = {}
        self.price = price
        for id in seat_ids:
            self.seats[id] = "avaliable"
    
    def get_available_seats(self):
        result = []
        for seat_id, status in self.seats.items():
            if status == "avaliable":
                result.append(seat_id)
        return result
    
    def hold_seats(self, seats_ids): 
        #seat_ids： list that select user seat, ["A1", "A2"]
        for seat_id in seats_ids:
            if seat_id not in self.seats:
                raise ValueError("seat is not exist")
            if self.seats.get(seat_id) != "avaliable":
                raise ValueError("seat is not avaliable")
        for seat_id in seats_ids:
            self.seats[seat_id] = "held"
        
    def book_seats(self, seats_ids):
        for seat_id in seats_ids:
            if self.seats.get(seat_id) != "held":
                raise ValueError("seat is not held")
        for seat_id in seats_ids:
            self.seats[seat_id] = "booked"   

    def release_seat(self, seats_ids):
        for seat_id in seats_ids:
            if seat_id in self.seats:
                self.seats[seat_id] = "avaliable"

class TicketingSystem:
    def __init__(self) -> None:
        self.events = {}
        self.reservations = {}
        
        self.next_reservation_id = 1
        self.next_ticket_id = 1

    def create_event(self, event_id, name)
    
    def reserve_seats(self):

    def pay_reservation(self):
    
    def cancel_reservation(self):

        

