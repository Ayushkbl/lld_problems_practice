from abc import ABC, abstractmethod

from parking_lot.vehicle.vehicle_size import VehicleSize

class Vehicle(ABC):

    @property
    @abstractmethod
    def size(self) -> VehicleSize:
        pass

    @property
    @abstractmethod
    def license_plate(self) -> str:
        pass