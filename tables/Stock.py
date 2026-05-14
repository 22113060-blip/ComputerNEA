stocks = []


class Stock:
    def __init__(self, dataList):
        self.id = stocks and stocks[-1].id + 1 or 0
        self.name = dataList[0]
        self.desc = dataList[1]
        self.price = dataList[2]
        self.amount = dataList[3]

        stocks.append(self)

    def set_details(self, dataList):
        self.name = dataList[0]
        self.desc = dataList[1]
        self.price = dataList[2]
        self.amount = dataList[3]

    def get_details(self):
        return [getattr(self, field) for field in self.__dict__]
