# from tables.Job import Job
from tables.Stock import Stock

items_used = []


class ItemUsed:
    def __init__(self, dataList):
        self.id = items_used and items_used[-1].id + 1 or 0
        self.stockId: Stock = dataList[0]
        self.jobId = dataList[1]

        items_used.append(self)

    def set_details(self, dataList):
        self.stockId = dataList[0]
        self.jobId = dataList[1]

    def get_details(self):
        return [getattr(self, field) for field in self.__dict__]
