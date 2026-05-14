from abc import ABC, abstractmethod
import tkinter as tk
from enum import Enum
from tkinter import ttk


class BaseScreen(ABC):
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Garage Management System")

        self.mainFrame = tk.Frame(self.root, padx=20, pady=20)
        self.mainFrame.pack(fill="both", expand=True)

        self.frameTop = tk.Frame(self.mainFrame)
        self.frameBottom = tk.Frame(self.mainFrame)

        self.frameTop.pack(fill="x", pady=(0, 15))
        self.frameBottom.pack(fill="x")

        self.beautify()

        self.fields = self.get_fields()

        self.entries = []
        for i, field in enumerate(self.fields):
            label = tk.Label(self.frameTop, text=field[1], anchor="w")

            widget = None
            match field[0]:
                case WidgetType.ENTRY:
                    widget = tk.Entry(self.frameTop)
                case WidgetType.COMBOBOX:
                    widget = ttk.Combobox(self.frameTop, values=[], width=20)
                    # widget.set(0)  # .current(0)

            label.grid(row=i, column=0, sticky="w", padx=10, pady=5)
            widget.grid(row=i, column=1, sticky="ew", padx=10, pady=5)

            self.entries.append(widget)

        self.frameTop.columnconfigure(1, weight=1)

        self.build_bottom(self.frameBottom)

    def beautify(self):
        self.root.wm_geometry("1080x550")

        self.backgroundColour = "#669bbc"
        buttonColour = "#4988C4"
        textColour = "#FFFFFF"

        self.root.configure(bg=self.backgroundColour)
        self.mainFrame.configure(bg=self.backgroundColour)
        self.frameTop.configure(bg=self.backgroundColour)
        self.frameBottom.configure(bg=self.backgroundColour)

        defaultFont = ("Arial", 13)

        self.root.option_add("*Font", defaultFont)
        self.root.option_add("*Label*Background", self.backgroundColour)
        self.root.option_add("*Label*Foreground", textColour)
        self.root.option_add("*Button*Background", buttonColour)
        self.root.option_add("*Button*Foreground", textColour)

        style = ttk.Style()
        style.theme_use("default")
        style.configure("TCombobox", padding=5)

    @abstractmethod
    def get_fields(self):
        pass

    def get_details(self):
        # data = {}
        # for field, entry in zip(self.fields, self.entries):
        #     data[field] = entry.get()
        # return data

        # data = []
        # for entry in self.entries:
        #     data.append(entry.get())
        # return data

        return [entry.get() for entry in self.entries]

    @abstractmethod
    def build_bottom(self, frame):
        pass

    def run(self):
        self.root.mainloop()


class WidgetType(Enum):
    ENTRY = 1
    COMBOBOX = 2
