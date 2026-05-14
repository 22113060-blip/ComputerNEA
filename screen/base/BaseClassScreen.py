from abc import abstractmethod

from screen.base.BaseScreen import BaseScreen
from screen.sub.EditScreen import EditScreen
from util.FileUtil import FileUtil
import tkinter as tk


class BaseClassScreen(BaseScreen):
    obj = None
    objs = None
    file_name = None
    fields = None

    def __init__(self):
        self.listbox_menu = None
        self.curr_list = None
        super().__init__()

    def get_fields(self):
        return self.fields

    def get_obj_list(self):
        return [obj.get_details()[:2] for obj in self.objs] or []  # [""]

    def update_menu(self):
        self.curr_list = self.get_obj_list()

        menu = self.listbox_menu
        menu.delete(0, tk.END)
        for obj in self.curr_list:
            menu.insert(tk.END, obj)

    def search_listbox(self, listbox):
        ### FileUtil.open_pickle_file ###
        if self.objs and self.curr_list:
            cur_sel = listbox.curselection()
            if cur_sel:
                list_id = cur_sel[0]  # index
                sel_id = self.curr_list[list_id][0]

                for obj in self.objs:
                    if obj.id == sel_id:
                        return obj

    def save(self):
        details = self.get_details()
        ###
        print("Saving: ", details)
        ###
        ### FileUtil.open_pickle_file ###
        self.obj(details)

        FileUtil.save_pickle_file(self.file_name, self.objs)
        self.update_menu()

    def edit(self, listbox):
        obj = self.search_listbox(listbox)
        if obj:
            EditScreen(obj, self.objs, self.file_name, self.fields, self.update_menu)

    @abstractmethod
    def pre_build(self, frame):
        pass

    @abstractmethod
    def post_build(self, frame, btnFrame):
        pass

    def build_bottom(self, frame):
        FileUtil.open_pickle_file(self.file_name, self.objs)

        self.pre_build(frame)

        saveButton = tk.Button(frame, text="Save", command=self.save)
        saveButton.grid(row=0, column=0, sticky="w", pady=(0, 8))

        scrollbar = tk.Scrollbar(frame, orient=tk.VERTICAL)
        self.listbox_menu = tk.Listbox(frame, yscrollcommand=scrollbar.set, height=15, width=50, exportselection=False)
        scrollbar.config(command=self.listbox_menu.yview)
        self.update_menu()

        self.listbox_menu.grid(row=1, column=0, sticky="ns")  # , fill=tk.BOTH, expand=True
        scrollbar.grid(row=1, column=1, sticky="ns")

        ###
        btnFrame = tk.Frame(frame, bg=self.backgroundColour)
        btnFrame.grid(row=1, column=2, sticky="nsew", padx=(10, 0))

        searchButton = tk.Button(btnFrame, text="Search", command=lambda: self.edit(self.listbox_menu))
        closeButton = tk.Button(btnFrame, text="Close", command=self.root.destroy, bg="#c0392b")

        searchButton.pack(pady=(0, 6))

        self.post_build(frame, btnFrame)

        closeButton.pack(side="bottom", pady=(6, 0))
