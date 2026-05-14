from abc import ABC
from screen.base.BaseClassScreen import BaseClassScreen
from screen.base.BaseScreen import WidgetType
from tables.Staff import employees, Staff


class StaffScreen(BaseClassScreen, ABC):
    obj = Staff
    objs = employees
    file_name = "staff"
    fields = [
        (WidgetType.ENTRY, "name"),
        (WidgetType.ENTRY, "phone"),
        (WidgetType.ENTRY, "email"),
    ]

    def pre_build(self, frame):
        pass

    def post_build(self, frame, btnFrame):
        pass
