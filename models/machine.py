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

    def determine_state(self):
        random_number = random.random()

        if random_number < 0.8:
            self.status = "Running"
        elif random_number < 0.9:
            self.status = "Idle"
        elif random_number < 0.97:
            self.status = "Maintenance"
        else:
            self.status = "Fault"

    def generate_sensor_data(self):
        self.determine_state()
        if self.status == "Running":
            self.temperature = round(random.uniform(35,60),2)
            self.vibration = round(random.uniform(0.10,1.20),2)
            self.power = round(random.uniform(4.5,8.5),2)
            self.rpm = random.randint(1450,1550)
        elif self.status == "Idle":

            self.temperature = round(random.uniform(25, 35), 2)
            self.vibration = round(random.uniform(0.00, 0.20), 2)
            self.power = round(random.uniform(0.5, 2.0), 2)
            self.rpm = 0
        elif self.status == "Maintenance":

            self.temperature = round(random.uniform(20, 30), 2)
            self.vibration = 0.00
            self.power = 0.00
            self.rpm = 0

        elif self.status == "Fault":

            self.temperature = round(random.uniform(70, 100), 2)
            self.vibration = round(random.uniform(2.0, 5.0), 2)
            self.power = round(random.uniform(8.0, 12.0), 2)
            self.rpm = random.randint(1200, 1700)
        
        self.timestamp = datetime.now()

    def get_database_tuple(self):
        return (
            self.machine_id,
            self.timestamp,
            self.temperature,
            self.vibration,
            self.power,
            self.rpm,
            self.status
        )


    