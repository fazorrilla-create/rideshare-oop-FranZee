from driver import DriverAccount
from passenger import PassengerAccount

passenger = PassengerAccount("Juan Dela Cruz")

passenger.top_up_wallet(500)

print("===== PASSENGER ACCOUNT =====")
print("Passenger:", passenger.name)
print("Payment: PHP 150")
passenger.pay_for_ride(150)

driver = DriverAccount("Pedro Santos", "ABC-1234")

driver.add_rating(4)
driver.add_rating(5)
driver.add_rating(3)

print("\n===== DRIVER ACCOUNT =====")
print("Driver:", driver.name)
print("Vehicle Plate:", driver.vehicle_plate)
print(driver.get_rating_info())
