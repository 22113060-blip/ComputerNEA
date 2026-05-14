work_sessions = []


class WorkSession:
    def __init__(self, dataList):
        self.id = work_sessions and work_sessions[-1].id + 1 or 0
        self.hours = dataList[0]

        self.jobId: int = dataList[1]  # TODO Cant have of type job since it loops back and forth
        self.staffId: int = dataList[2]  # TODO Cant have of type job since it loops back and forth

        work_sessions.append(self)

    def set_details(self, dataList):
        self.hours = dataList[0]
        self.jobId = dataList[1]  # remove?
        self.staffId = dataList[2]  # remove?

    def get_details(self):
        return [getattr(self, field) for field in self.__dict__]
