from standard_ride import StandardRide
from premium_ride import PremiumRide
from dispatcher import RideDispatcher

ride1 = StandardRide(5)
ride2 = StandardRide(10)

ride3 = PremiumRide(8, "Sandwich")
ride4 = PremiumRide(12, "Juice")

friday_night_queue = [ride1, ride2, ride3, ride4]

dispatcher = RideDispatcher()

dispatcher.process_ride_queue(friday_night_queue)

