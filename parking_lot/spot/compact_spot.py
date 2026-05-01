from typing import Optional

from parking_lot.spot.parking_spot import ParkingSpot
from parking_lot.vehicle.vehicle import Vehicle
from parking_lot.vehicle.vehicle_size import VehicleSize

class CompactSpot(ParkingSpot):

    def __init__(self, spot_number: int) -> None:
        self._spot_number = spot_number
        self._size = VehicleSize.SMALL
        self._vehicle: Optional[Vehicle] = None
    
    def occupy(self, vehicle: Vehicle) -> None:
        self._vehicle = vehicle

    def vacate(self) -> None:
        self._vehicle = None
    
    def is_available(self) -> bool:
        return self._vehicle is None
    
    @property
    def size(self) -> VehicleSize:
        return self._size

    @property
    def spot_number(self) -> int:
        return self._spot_number

        
