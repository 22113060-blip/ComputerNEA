from abc import ABC

from screen.base.BaseClassScreen import BaseClassScreen
from screen.base.BaseScreen import WidgetType
from tables.ItemUsed import ItemUsed, items_used
from tables.Job import jobs
from tables.Stock import stocks
from util.FileUtil import FileUtil


class ItemsUsedScreen(BaseClassScreen, ABC):
    obj = ItemUsed
    objs = items_used
    file_name = "items_used"
    fields = [
        (WidgetType.COMBOBOX, "stockId", stocks),
        (WidgetType.COMBOBOX, "jobId", jobs),
    ]

    def __init__(self, job=None):
        self.job = job
        super().__init__()

    def get_obj_list(self):
        if self.job:
            return [
                       [(d := obj.get_details())[0], next((f"{s.name} (x{s.amount} left)" for s in stocks if s.id == d[1]))]
                       for obj in self.objs
                       if int(obj.jobId) == int(self.job.id)
                   ] or []
        return [obj.get_details()[:2] for obj in self.objs] or []

    def save(self):
        details = self.get_details()
        details[0] = int(details[0].split(" - ")[0])

        for stock in stocks:
            if stock.id == details[0]:
                if int(stock.amount) <= 0:
                    print("Out of stock!")  # could make this a popup
                    return
                stock.amount = str(int(stock.amount) - 1)
                break

        self.obj(details)

        FileUtil.save_pickle_file(self.file_name, self.objs)
        FileUtil.save_pickle_file("stock", stocks)

        self.update_menu()

    def pre_build(self, frame):
        FileUtil.open_pickle_file("stock", stocks)

        stockWidget = self.entries[0]
        jobWidget = self.entries[1]

        stock_values = [f"{stock.id} - {stock.name} (x{stock.amount} left)" for stock in stocks]
        stockWidget["values"] = stock_values

        job_values = [job.id for job in jobs]
        jobWidget["values"] = job_values

        try:
            if self.job:
                jobWidget.set(job_values.index(self.job.id))
        except ValueError:
            pass

    def post_build(self, frame, btnFrame):
        pass
