from datetime import date, timedelta

class Room:
    def __init__(self, room_id, roomtype, price):
        self.room_id = room_id
        self.roomtype = roomtype
        self.price = price

class Hotel:
    def __init__(self):
        self.rooms = {}
        self.bookings = {}
        """
        key: book_id
        {
        "booking_id": 1,
        "guest_name": "Alice",
        "room_id": 101,
        "check_in": date(2026, 6, 16),
        "check_out": date(2026, 6, 18),
        "status": "booked",
        "total_price": 200
    },
        """

        self.nxt_booking_id = 1

    def add_room(self, room_id, roomtype, price):
        self.rooms[room_id] = Room(room_id, roomtype, price)

    def is_room_available(self, room, checkin, checkout):
        for booking in self.bookings:
            if self.bookings[booking]["room_id"] != room.room_id:
                continue
            old_in = self.bookings[booking]["check_in"]
            old_out = self.bookings[booking]["check_out"]

            if checkin < old_out and checkout > old_in:
                return False
        return True


    def check_avaliable_room(self, roomtype, checkin, checkout):
        results = []
        for id in self.rooms:
            if self.rooms[id].roomtype == roomtype and self.is_room_available(self.rooms[id], checkin, checkout):
                results.append(self.rooms[id])

        return results
        
    def bookroom(self, guest, roomtype, checkin, checkout):
        avaliable_room = self.check_avaliable_room(roomtype, checkin, checkout)

        if len(avaliable_room) == 0:
            print("No avaliable room")
            return
        select_room = avaliable_room[0]
        fee = select_room.price * (checkout - checkin).days
        book_id = self.nxt_booking_id
        self.bookings[self.nxt_booking_id] = {
            "booking_id": self.nxt_booking_id,
            "guest_name": guest,
            "room_id": select_room.room_id,
            "check_in": checkin,
            "check_out": checkout,
            "status": "booked",
            "total_price": fee
        }
        self.nxt_booking_id += 1
        return book_id

    def check_in(self, booking_id, today):
        if booking_id not in self.bookings:
            print("Not found booking")
            return
        book = self.bookings[booking_id]
        book["status"] = "checked_in"
        return True
    

    def check_out(self, booking_id, today):
        if booking_id not in self.bookings:
            print("Not found booking")
            return
        book = self.bookings[booking_id]
        book["status"] = "checked_out"
        return True