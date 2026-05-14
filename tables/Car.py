cars = []


class Car:
    def __init__(self, dataList):
        self.id = dataList[0]  # car registration
        self.make = dataList[1]
        self.model = dataList[2]

        self.owner = None

        cars.append(self)

    def set_details(self, dataList):
        self.id = dataList[0]
        self.make = dataList[1]
        self.model = dataList[2]

    def get_details(self):
        return [getattr(self, field) for field in self.__dict__]
