from Vehicle import Vehicle
from VehicleSize import VehicleSize

class Bike (Vehicle):

    def __init__(self , number: int):

        super().__init__(number,VehicleSize.SMALL)




