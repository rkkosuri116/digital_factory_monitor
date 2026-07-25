import random 
from datetime import datetime

class Machine:
    def __init__(self,machine_id,name,location,machine_type):

        #Static information
        self.machine_id = machine_id
        self.name = name
        self.location = location
        self.machine_type = machine_type

        #Dynamic information
        self.status = "Running"
        self.temperature = None
        self.vibration = None
        self.power = None
        self.rpm = None
        self.timestamp = None
        