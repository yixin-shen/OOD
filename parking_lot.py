from datetime import datetime
import math

class Vehicle:
     def __init__(self, plate, vtype):
        self.plate = plate
        self.vtype = vtype

class Spot:
    def __init__(self, sid, stype):
        self.sid = sid
        self.stype = stype
        self.avaliable = True
    
    def fit(self, vehicle):
        if self.avaliable and self.stype == vehicle.vtype:
            return True
        return False

class ParkingLot:
    def __init__(self, spot_counts, rates):
        self.spots = []
        self.rates = rates
        self.parked = {}

        sid = 1
        for stype, count in spot_counts.items():
            for _ in range(count):
                self.spots.append(Spot(sid, stype))
                sid += 1
        
    def find_spot(self, vehicle):
        for spot in self.spots:
            if spot.avaliable and spot.fit(vehicle):
                return spot
        return None

    def enter(self, vehicle, start = None):
        if vehicle.plate in self.parked:
            print("parked")
            return None

        spot = self.find_spot(vehicle)
        if not spot:
            print("no extra spot")
            return None
        if start is None:
            start = datetime.now()
        
        spot.avaliable = False
        self.parked[vehicle.plate] = {
            "vehicle": vehicle,
            "spot": spot,
            "start_time": start
        }

        return self.parked[vehicle.plate]

    def exit(self, vehicle, end = None):
        if vehicle.plate not in self.parked:
            print("Vehicle not found")
            return None
        if end is None:
            end = datetime.now()
        
        ticket = self.parked[vehicle.plate]
        spot = ticket["spot"]
        start = ticket["start_time"]

        duration = end - start
        
        fee = self.calculate(vehicle, duration)

        spot.avaliable = True
        del self.parked[vehicle.plate]
        return fee

    def calculate(self, vehicle, time):
        type = vehicle.vtype
        hours = max(1, (math.ceil(time.total_seconds()/3600)))
        return self.rates[type] * hours

    def avalibale_count(self, vtype= None):
        count = 0
        for spot in self.spots:
            if spot.avaliable and (spot.stype == vtype or not vtype):
                count += 1
        return count

from datetime import timedelta

# 1. 初始化停车场配置
spot_counts = {
    "car": 2,
    "truck": 1,
    "motorcycle": 1
}

rates = {
    "car": 5,
    "truck": 10,
    "motorcycle": 2
}

lot = ParkingLot(spot_counts, rates)

# 2. 创建车辆
car1 = Vehicle("ABC123", "car")
car2 = Vehicle("XYZ999", "car")
car3 = Vehicle("CCC888", "car")
truck1 = Vehicle("TRK111", "truck")

# 3. 查看初始可用车位
print("Initial car spots:", lot.avalibale_count("car"))      # 2
print("Initial truck spots:", lot.avalibale_count("truck"))  # 1
print("Initial total spots:", lot.avalibale_count())         # 4

# 4. car1 进入停车场
start = datetime.now()
ticket1 = lot.enter(car1, start)

print("Car1 ticket:", ticket1)
print("Car1 spot id:", ticket1["spot"].sid)
print("Car spots after car1 enters:", lot.avalibale_count("car"))  # 1

# 5. car2 进入停车场
ticket2 = lot.enter(car2, start)

print("Car2 spot id:", ticket2["spot"].sid)
print("Car spots after car2 enters:", lot.avalibale_count("car"))  # 0

# 6. car3 尝试进入，但 car spot 已经满了
ticket3 = lot.enter(car3, start)

print("Car3 ticket:", ticket3)  # None

# 7. truck1 进入停车场
ticket4 = lot.enter(truck1, start)

print("Truck1 spot id:", ticket4["spot"].sid)
print("Truck spots after truck1 enters:", lot.avalibale_count("truck"))  # 0

# 8. car1 停了 2 小时 30 分钟后离开
end = start + timedelta(hours=2, minutes=30)

fee = lot.exit(car1, end)

print("Car1 fee:", fee)  # 15，因为 car rate = 5/hour，2.5 小时向上取整成 3 小时

# 9. car1 离开后，car spot 又空出来一个
print("Car spots after car1 exits:", lot.avalibale_count("car"))  # 1

# 10. car3 现在可以进入了
ticket5 = lot.enter(car3, end)

print("Car3 new ticket:", ticket5)
print("Car3 spot id:", ticket5["spot"].sid)
print("Car spots after car3 enters:", lot.avalibale_count("car"))  # 0