import tkinter as tk

from screen.base.BaseScreen import BaseScreen, WidgetType
from util.FileUtil import FileUtil


class EditScreen(BaseScreen):  # Form
    def __init__(self, obj: classmethod, objs: list, file_name: str, fields: list, update_callback):
        self.obj = obj
        self.objs = objs
        self.file_name = file_name
        self.fields = fields
        self.update_callback = update_callback
        super().__init__()

    def get_fields(self):
        return self.fields

    def edit(self):
        details = self.get_details()
        ###
        print("Editing: ", details)
        ###
        self.obj.set_details(details)

        FileUtil.save_pickle_file(self.file_name, self.objs)
        self.update_callback()

    def delete(self):  # TODO DO CONFIRMATION SCREEN ###
        ###
        print("Deleting: ", self.get_details())
        ###

        self.objs.pop(self.objs.index(self.obj))

        FileUtil.save_pickle_file(self.file_name, self.objs)
        self.update_callback()

        self.root.destroy()  # maybe higher up

    def build_bottom(self, frame):
        details = self.obj.get_details()
        for i, entry in enumerate(self.entries):
            value = details[i + 1]

            if self.fields[i][0] == WidgetType.ENTRY:
                entry.delete(0, tk.END)
                entry.insert(0, value)
            elif self.fields[i][0] == WidgetType.COMBOBOX:
                entry['values'] = [obj.id for obj in self.fields[i][2]]

                try:
                    index = entry['values'].index(str(value))
                    entry.set(index)
                except ValueError:
                    entry.set(value or "")

        editButton = tk.Button(frame, text="Edit", command=self.edit)
        deleteButton = tk.Button(frame, text="Delete", command=self.delete)
        closeButton = tk.Button(frame, text="Close", command=self.root.destroy, bg="#c0392b")

        editButton.grid(row=0, column=0)
        deleteButton.grid(row=0, column=1)
        tk.Label(frame).grid(row=0, column=2)  # Empty Label
        tk.Label(frame).grid(row=0, column=3)  # Empty Label
        closeButton.grid(row=0, column=4)
