from abc import ABC

from screen.base.BaseClassScreen import BaseClassScreen
from screen.base.BaseScreen import WidgetType
from tables.Job import jobs
from tables.Staff import employees
from tables.WorkSession import WorkSession, work_sessions


class WorkSessionScreen(BaseClassScreen, ABC):  # Job Form
    obj = WorkSession
    objs = work_sessions
    file_name = "work_sessions"
    fields = [
        (WidgetType.ENTRY, "hours"),
        (WidgetType.COMBOBOX, "jobId", jobs),
        (WidgetType.COMBOBOX, "staffId", employees),
    ]

    def __init__(self, job=None, staff=None):
        self.job = job
        self.staff = staff
        super().__init__()

    def get_obj_list(self):
        if self.job:
            return [
                [(d := obj.get_details())[0], f'{str(d[1])} hours']
                for obj in self.objs
                if int(obj.jobId) == int(self.job.id)
            ] or []

    def pre_build(self, frame):
        jobIdWidget = self.entries[1]
        staffIdWidget = self.entries[2]

        job_values = [job.id for job in jobs]
        staff_values = [staff.id for staff in employees]
        jobIdWidget["values"] = job_values
        staffIdWidget["values"] = staff_values

        try:
            if self.job:
                jobIdWidget.set(job_values.index(self.job.id))
            if self.staff:
                staffIdWidget.set(staff_values.index(self.staff.id))
        except ValueError:
            pass

    def post_build(self, frame, btnFrame):
        pass
