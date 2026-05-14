import tkinter as tk
from abc import ABC

from screen.ItemUsedScreen import ItemsUsedScreen
from screen.WorkSessionScreen import WorkSessionScreen
from screen.base.BaseClassScreen import BaseClassScreen
from screen.base.BaseScreen import WidgetType
from tables.Job import Job, jobs


class JobScreen(BaseClassScreen, ABC):  # Job Form
    obj = Job
    objs = jobs
    file_name = "jobs"
    fields = [
        (WidgetType.ENTRY, "registration"),
        (WidgetType.ENTRY, "date set"),
        (WidgetType.ENTRY, "description"),
    ]

    def view_work_sessions(self, listbox):
        job = self.search_listbox(listbox)
        if job:
            WorkSessionScreen(job).run()

    def view_items_used(self, listbox):
        job = self.search_listbox(listbox)
        if job:
            ItemsUsedScreen(job).run()

    def pre_build(self, frame):
        pass

    def post_build(self, frame, btnFrame):
        viewWorkSessionsButton = tk.Button(btnFrame, text="View Work Sessions",
                                           command=lambda: self.view_work_sessions(self.listbox_menu))
        viewItemsUsedButton = tk.Button(btnFrame, text="View Items Used",
                                        command=lambda: self.view_items_used(self.listbox_menu))

        viewWorkSessionsButton.pack(pady=(0, 6))
        viewItemsUsedButton.pack()
