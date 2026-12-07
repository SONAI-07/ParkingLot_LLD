from Vehicle import Vehicle
from VehicleSize import VehicleSize

class Truck (Vehicle):

    def __init__(self,number:int):
        super().__init__(number , VehicleSize.LARGE)