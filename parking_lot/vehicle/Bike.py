from parking_lot.vehicle.vehicle import Vehicle
from parking_lot.vehicle.vehicle_size import VehicleSize

class Bike(Vehicle):

    def __init__(self, license_plate: str) -> None:
        self._license_plate = license_plate
        self._size = VehicleSize.SMALL
    
    @property
    def size(self) -> VehicleSize:
        return self._size
    
    @property
    def license_plate(self) -> str:
        return self._license_plate
    