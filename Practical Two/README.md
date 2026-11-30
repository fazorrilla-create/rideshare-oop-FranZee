PRACTICAL 2: EXPANSION AND DISPATCHER SYSTEM

Project Description
  This project expands the ride-sharing system by introducing different ride types and a dispatcher. It demonstrates how inheritance, method overriding, and polymorphism allow different ride classes to be processed through a common system.

Project Files

- base_ride.py - Contains the abstract Ride parent class.
- standard_ride.py - Contains the StandardRide subclass.
- premium_ride.py - Contains the PremiumRide subclass.
- dispatcher.py - Contains the RideDispatcher class, which processes a queue of rides.
- main.py - Creates ride objects, places them in a queue, and runs the dispatcher.

Features

- Supports Standard and Premium ride types.
- Calculates fares based on the ride type and distance.
- Displays ride information and receipts.
- Includes complimentary snacks for Premium rides.
- Processes multiple rides through a dispatcher.
- Calculates the total revenue from all completed rides.

OOP Concepts Used

- Abstraction: The Ride class provides the required methods for all ride types.
- Inheritance: StandardRide and PremiumRide inherit from the Ride parent class.
- Encapsulation: Private attributes protect ride-specific information.
- Method Overriding: Each ride subclass provides its own implementation of the parent class methods.
- Polymorphism: The dispatcher processes different ride objects using the same methods.

Group Members
Zyrene Jewel T. Alforque
Franz Antonnete A. Zorilla
