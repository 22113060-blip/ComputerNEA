from tables.Car import Car

customers = []


# TODO @dataclasses
class Customer:
    def __init__(self, dataList):
        self.id = customers and customers[-1].id + 1 or 0
        self.name = dataList[0]
        self.phone = dataList[1]
        self.email = dataList[2]

        self.cars: list[int] = []

        customers.append(self)

    def set_details(self, dataList):
        self.name = dataList[0]
        self.phone = dataList[1]
        self.email = dataList[2]

    def get_details(self):
        return [getattr(self, field) for field in self.__dict__]
        # return [self.id, self.name, self.phone, self.email, self.cars]

    def add_car(self, car: Car):
        self.cars.append(car)
        car.owner = self
