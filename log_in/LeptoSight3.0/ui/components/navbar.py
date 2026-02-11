import customtkinter as ctk
from PIL import Image
from seeds.constants import (
    LOGO_PATH,
)


class DashboardPage(ctk.CTkFrame):
    def __init__(self, master, controller):
        super().__init__(master)
        self.controller = controller

        self.nav_frame = ctk.CTkFrame(self, width=80)
        self.nav_frame.pack(side=ctk.LEFT, fill=ctk.Y)
        self.logo_img = ctk.CTkImage(Image.open(LOGO_PATH), size=(140, 140))
        self.logo_label = ctk.CTkLabel(self, image=self.logo_img, text="")
        self.logo_label.place(x=500, y=800)
