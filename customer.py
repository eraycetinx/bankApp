import datetime

class Customer:
    def __init__(self, name: str, password: str, location: str, job: str):
        self.name = name
        self.password = password
        self.location = location
        self.job = job
        self.createdAt = datetime.datetime.now()
        self.money = 0

