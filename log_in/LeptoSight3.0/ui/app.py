import customtkinter as ctk
from .pages.login import LoginPage


class App(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.frames = dict()
        self.geometry("600x750")
        self.title("LeptoSight")
        self.frames["LoginPage"] = LoginPage(self, self)

        self.change_window("LoginPage")

    def change_window(self, name):
        for frame in self.frames.values():
            frame.pack()

        self.frames[name].pack(fill=ctk.BOTH, expand=True)
