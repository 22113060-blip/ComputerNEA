import tkinter as tk

from screen.StaffScreen import StaffScreen
from screen.StockScreen import StockScreen
from screen.base.BaseScreen import BaseScreen
from screen.CustomerScreen import CustomerScreen
from screen.JobScreen import JobScreen


class MainScreen(BaseScreen):  # Job Form
    def get_fields(self):
        return []

    def build_bottom(self, frame):
        self.root.wm_geometry("580x300")

        container = tk.Frame(frame, bg=self.backgroundColour)
        container.pack(expand=True)

        title = tk.Label(container, text="Main Menu", font=("Arial", 21, "bold"))
        title.grid(row=0, column=0, columnspan=4, pady=(0, 7))

        customersButton = tk.Button(container, text="Customers", width=15,
                                    command=lambda: CustomerScreen().run())
        jobsButton = tk.Button(container, text="Jobs", width=15,
                               command=lambda: JobScreen().run())
        staffButton = tk.Button(container, text="Staff", width=15,
                                command=lambda: StaffScreen().run())
        stockButton = tk.Button(container, text="Stock", width=15,
                                command=lambda: StockScreen().run())
        closeButton = tk.Button(container, text="Close", width=15, bg="#c0392b",
                                command=self.root.destroy)

        customersButton.grid(row=1, column=0, padx=10, pady=8)
        jobsButton.grid(row=1, column=1, padx=10, pady=8)
        staffButton.grid(row=2, column=0, padx=10, pady=10)
        stockButton.grid(row=2, column=1, padx=10, pady=10)
        closeButton.grid(row=3, column=0, columnspan=3, pady=(25, 0))
