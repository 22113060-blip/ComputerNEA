from tables.WorkSession import WorkSession

employees = []


# TODO @dataclasses
class Staff:
    def __init__(self, dataList):
        self.id = employees and employees[-1].id + 1 or 0
        self.name = dataList[0]
        self.phone = dataList[1]
        self.email = dataList[2]

        self.work_sessions: list[WorkSession] = []

        employees.append(self)

    def set_details(self, dataList):
        self.name = dataList[0]
        self.phone = dataList[1]
        self.email = dataList[2]

    def get_details(self):
        return [getattr(self, field) for field in self.__dict__]

    def add_work_session(self, work_session: WorkSession):
        self.work_sessions.append(work_session)
        work_session.staffId = self
