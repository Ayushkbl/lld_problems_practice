from typing import Dict, List, Optional

from parking_lot.vehicle.vehicle import Vehicle
from parking_lot.spot.parking_spot import ParkingSpot
from parking_lot.vehicle.vehicle_size import VehicleSize

class ParkingManager:

    def __init__(self, available_spots: Dict[VehicleSize, List[ParkingSpot]]) -> None:
        self._available_spots: Dict[VehicleSize, List[ParkingSpot]] = available_spots
        self._vehicle_to_spot_map: Dict[Vehicle, ParkingSpot] = dict()
    
    def find_spot_for_vehicle(self, vehicle: Vehicle) -> Optional[ParkingSpot]:
        vehicle_size = vehicle.size
        print(vehicle_size)
        print(f"Available_spots: {[spot.is_available() for spot in self._available_spots.get(vehicle_size, [])]}")

        for size in VehicleSize:
            if size.value >= vehicle_size.value:
                for spot in self._available_spots.get(size, []):
                    if spot.is_available():
                        return spot

        return None

    def park_vehicle(self, vehicle: Vehicle) -> Optional[ParkingSpot]:
        
        spot = self.find_spot_for_vehicle(vehicle)
        
        print("Check for spot")
        if spot:
            spot.occupy(vehicle)
            self._vehicle_to_spot_map[vehicle] = spot
            self._available_spots.get(spot.size, []).remove(spot)
            return spot
        
        print("None allocated in park_vehicle")
        return None

    def unpark_vehicle(self, vehicle: Vehicle) -> None:
        
        spot = self._vehicle_to_spot_map.pop(vehicle)

        if spot:
            spot.vacate()
            self._available_spots.get(spot.size, []).append(spot)
        
    def find_vehicle_spot(self, vehicle: Vehicle) -> Optional[ParkingSpot]:
        return self._vehicle_to_spot_map.get(vehicle)