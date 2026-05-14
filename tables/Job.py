from tables.Car import Car
from tables.ItemUsed import ItemUsed
from tables.WorkSession import WorkSession

jobs = []


class Job:
    def __init__(self, dataList):
        self.id = jobs and jobs[-1].id + 1 or 0
        self.carId: Car = dataList[0]
        self.dateSet = dataList[1]  # remove?? too much
        self.desc = dataList[2]

        self.work_sessions = None  # : list[WorkSession]
        self.items_used: list[ItemUsed] = None

        jobs.append(self)

    def set_details(self, dataList):
        self.dateSet = dataList[0]
        self.desc = dataList[1]

    def get_details(self):
        return [getattr(self, field) for field in self.__dict__]

    def add_work_session(self, work_session: WorkSession):
        self.work_sessions.append(work_session)
        work_session.jobId = self

    def add_item_used(self, item_used: ItemUsed):
        self.items_used.append(item_used)
        item_used.jobId = self
