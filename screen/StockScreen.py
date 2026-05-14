from abc import ABC

from screen.base.BaseClassScreen import BaseClassScreen
from screen.base.BaseScreen import WidgetType
from tables.Stock import Stock, stocks


class StockScreen(BaseClassScreen, ABC):
    obj = Stock
    objs = stocks
    file_name = "stock"
    fields = [
        (WidgetType.ENTRY, "name"),
        (WidgetType.ENTRY, "description"),
        (WidgetType.ENTRY, "price"),
        (WidgetType.ENTRY, "amount"),
    ]

    def pre_build(self, frame):
        pass

    def post_build(self, frame, btnFrame):
        pass
