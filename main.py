class Vehicle:
    def __init__(self, plate_number, fuel_capacity=100):
        self.__plate_number = plate_number
        self.__fuel_level = 0.0
        self.__mileage = 0.0
        self.__fuel_capacity = fuel_capacity

    def get_plate_number(self):
        return self.__plate_number

    def get_fuel_level(self):
        return self.__fuel_level

    def get_mileage(self):
        return self.__mileage

    def refuel(self, amount):
        if amount <= 0:
            return False
        new_level = self.__fuel_level + amount
        if new_level > self.__fuel_capacity:
            new_level = self.__fuel_capacity
        self.__fuel_level = new_level
        return True

    def drive(self, distance):
        if distance <= 0:
            return False
        fuel_needed = distance * 0.1  
        if self.__fuel_level >= fuel_needed:
            self.__fuel_level -= fuel_needed
            self.__mileage += distance
            return True
        return False

    def get_status(self):
        return (f"[{self.__plate_number}] | "
                f"Yonilg'i: {self.__fuel_level:.1f}/{self.__fuel_capacity} L | "
                f"Yurgan: {self.__mileage:.1f} km")


class FleetManager:
    def __init__(self):
        self.__vehicles = {}

    def add_vehicle(self, vehicle):
        plate = vehicle.get_plate_number()
        self.__vehicles[plate] = vehicle
        print(f"Transport qo'shildi: {plate}")

    def refuel_vehicle(self, plate, amount):
        vehicle = self.__vehicles.get(plate)
        if vehicle and vehicle.refuel(amount):
            print(f"{plate} ga {amount} L yonilg'i quyildi.")
            return True
        print(f"Xato: {plate} topilmadi yoki noto'g'ri miqdor.")
        return False

    def get_vehicle(self, plate):
        return self.__vehicles.get(plate)

    def list_vehicles(self):
        return list(self.__vehicles.values())


class Driver:
    def __init__(self, name):
        self.__name = name

    def drive_vehicle(self, fleet_manager, plate, distance):
        vehicle = fleet_manager.get_vehicle(plate)
        if not vehicle:
            print(f"Xato: {plate} topilmadi.")
            return False
        if vehicle.drive(distance):
            print(f"{self.__name} haydadi: {plate} — {distance} km")
            return True
        print(f"Xato: {plate} da yetarli yonilg'i yo'q!")
        return False

    def check_vehicle(self, fleet_manager, plate):
        vehicle = fleet_manager.get_vehicle(plate)
        if vehicle:
            print(f"Ma'lumot: {vehicle.get_status()}")
            return vehicle.get_status()
        print(f"Xato: {plate} topilmadi.")
        return None


def main():
    fleet = FleetManager()

    car1 = Vehicle("01A234BC", 60)
    car2 = Vehicle("50K777LM", 80)
    truck = Vehicle("90T555NP", 200)

    fleet.add_vehicle(car1)
    fleet.add_vehicle(car2)
    fleet.add_vehicle(truck)

    driver = Driver("Olim")

    print("\n=== Transport Kompaniyasi Tizimiga Xush Kelibsiz ===\n")

    while True:
        print("\n1. Haydovchi sifatida haydash")
        print("2. Yonilg'i quyish (Faqat menejer)")
        print("3. Transport holatini ko'rish")
        print("4. Barcha transportlar")
        print("5. Chiqish")
        choice = input("\nTanlovingiz (1-5): ").strip()

        if choice == '1':
            plate = input("Davlat raqami: ").strip().upper()
            try:
                dist = float(input("Masofa (km): ").strip())
                driver.drive_vehicle(fleet, plate, dist)
            except ValueError:
                print("Iltimos, raqam kiriting.")

        elif choice == '2':
            print("Bu faqat FleetManager uchun!")
            plate = input("Davlat raqami: ").strip().upper()
            try:
                amount = float(input("Yonilg'i miqdori (L): ").strip())
                fleet.refuel_vehicle(plate, amount)
            except ValueError:
                print("Iltimos, raqam kiriting.")

        elif choice == '3':
            plate = input("Davlat raqami: ").strip().upper()
            driver.check_vehicle(fleet, plate)

        elif choice == '4':
            print("\nBarcha transportlar:")
            for v in fleet.list_vehicles():
                print(f"  - {v.get_status()}")

        elif choice == '5':
            print("Dastur tugadi. Xayr!")
            break

        else:
            print("Noto'g'ri tanlov. 1-5 oralig'ida raqam kiriting.")


if __name__ == "__main__":
    main()
