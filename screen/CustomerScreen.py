from abc import ABC

from screen.base.BaseClassScreen import BaseClassScreen
from screen.base.BaseScreen import WidgetType
from tables.Customer import customers, Customer


class CustomerScreen(BaseClassScreen, ABC):  # CustomerForm
    obj = Customer
    objs = customers
    file_name = "customers"
    fields = [
        (WidgetType.ENTRY, "name"),
        (WidgetType.ENTRY, "phone"),
        (WidgetType.ENTRY, "email"),
    ]

    def pre_build(self, frame):
        pass

    def post_build(self, frame, btnFrame):
        pass
