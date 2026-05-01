from datetime import datetime
from typing import Optional

from parking_lot.spot.parking_spot import ParkingSpot
from parking_lot.vehicle.vehicle import Vehicle


class Ticket:

    def __init__(self, ticket_id: str, vehicle: Vehicle, parking_spot: ParkingSpot, entry_time: datetime):
        self._ticket_id = ticket_id
        self._vehicle = vehicle
        self._parking_spot = parking_spot
        self._entry_time = entry_time
        self._exit_time = None

    @property
    def ticket_id(self) -> str:
        return self._ticket_id

    @property
    def vehicle(self) -> Vehicle:
        return self._vehicle

    @property
    def parking_spot(self) -> ParkingSpot:
        return self._parking_spot
    
    @property
    def entry_time(self) -> datetime:
        return self._entry_time

    @property
    def exit_time(self) -> Optional[datetime]:
        return self._exit_time
    
    @exit_time.setter
    def exit_time(self, exit_time: datetime) -> None:
        self._exit_time = exit_time
    
    def calculate_parking_duration(self):
        
        exit_time = self._exit_time if self._exit_time else datetime.now()
        duration = exit_time - self._entry_time

        return (duration.seconds / 60)
