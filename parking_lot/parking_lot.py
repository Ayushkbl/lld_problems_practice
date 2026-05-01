from datetime import datetime
import uuid

from parking_lot.fare.fare_calculator import FareCalculator
from parking_lot.fare.ticket import Ticket
from parking_lot.spot.parking_manager import ParkingManager
from parking_lot.vehicle.vehicle import Vehicle


class ParkingLot:

    def __init__(self, parking_manager: ParkingManager, fare_calculator: FareCalculator):
        self._parking_manager = parking_manager
        self._fare_calculator = fare_calculator
    
    def enter_vehicle(self, vehicle: Vehicle):
        spot = self._parking_manager.park_vehicle(vehicle)
        print("Checking in enter_vehicle")

        if spot:
            print("Spot was allocated")
            ticket = Ticket(self.generate_ticket_id(), vehicle, spot, datetime.now())
            return ticket
        
        print("No spot allocated")
        return None

    def leave_vehicle(self, ticket: Ticket):
        
        if ticket and not ticket.exit_time:
            ticket.exit_time = datetime.now()
            self._parking_manager.unpark_vehicle(ticket.vehicle)
            self._fare_calculator.calculate_fare(ticket)

    @staticmethod
    def generate_ticket_id():
        return f"TICKET-{uuid.uuid4()}"