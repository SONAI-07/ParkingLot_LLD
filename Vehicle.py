from abc import ABC
from VehicleSize import VehicleSize

class Vehicle(ABC):

    def __init__(self, vehicle_number:int, size:VehicleSize):

        self.vehicle_number = vehicle_number
        self.size = size

