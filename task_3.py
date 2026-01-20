class VEHICLE:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year
    def start(self):
        return f"{self.brand} nəqliyyat vasitəsi işə düşdü"
class CAR(VEHICLE):
    def __init__(self, brand, year, door_number):
        super().__init__(brand, year)
        self.door_number = door_number
    def start(self):
        return f"{self.door_number} qapılı {self.brand} işə düşdü"
class BIKE(VEHICLE):
    def __init__(self, brand, year, bike_type):
        super().__init__(brand, year)
        self.bike_type = bike_type
    def start(self):
        return f"{self.bike_type} növ motosiklet işə düşdü"

v1 = VEHICLE("Ferrari", 2026)
c1 = CAR("Hyundai", 2026, 4)
b1 = BIKE("Harley", 1989, "Mountain")

print(v1.start())
print(c1.start())
print(b1.start())