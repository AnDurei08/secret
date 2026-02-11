import customtkinter as ctk
from PIL import Image
from seeds.constants import LOGO_PATH


class LoginPage(ctk.CTkFrame):
    def __init__(self, master, controller=None):
        super().__init__(master, fg_color="#D1D5DB")

        # ================= HEADER =================
        self.header_frame = ctk.CTkFrame(
            self,
            width=600,
            height=150,
            fg_color="#0F2A44",
            corner_radius=0,
        )
        self.header_frame.place(x=0, y=0)

        # LOGO
        self.logo_img = ctk.CTkImage(
            Image.open(LOGO_PATH),
            size=(140, 130),
        )

        self.logo_label = ctk.CTkLabel(
            self.header_frame,
            image=self.logo_img,
            text="",
        )
        self.logo_label.place(x=230, y=10)

        # ================= BODY =================
        self.body_frame = ctk.CTkFrame(
            self,
            width=600,
            height=600,
            fg_color="#E5E7EB",
            corner_radius=0,
        )
        self.body_frame.place(x=0, y=150)

        # LOGIN TITLE
        self.login_title = ctk.CTkLabel(
            self.body_frame,
            text="Log in",
            font=("Arial", 24, "bold"),
            text_color="#1F2937",
        )
        self.login_title.place(x=260, y=40)

        # LOGIN CARD
        self.card = ctk.CTkFrame(
            self.body_frame,
            width=320,
            height=220,
            fg_color="white",
            corner_radius=10,
        )
        self.card.place(x=140, y=115)

        # EMAIL LABEL
        ctk.CTkLabel(self.card, text="Email").place(x=20, y=20)

        # EMAIL ENTRY
        self.email_entry = ctk.CTkEntry(
            self.card,
            placeholder_text="Enter email",
            width=280,
            height=30,
        )
        self.email_entry.place(x=20, y=45)

        # PASSWORD LABEL
        ctk.CTkLabel(self.card, text="Password").place(x=20, y=80)

        # PASSWORD ENTRY
        self.password_entry = ctk.CTkEntry(
            self.card,
            placeholder_text="Enter password",
            show="*",
            width=280,
            height=30,
        )
        self.password_entry.place(x=20, y=105)

        # SIGN IN BUTTON
        self.login_btn = ctk.CTkButton(
            self.card,
            text="Sign in",
            width=280,
            height=30,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
        )
        self.login_btn.place(x=20, y=150)

        # BACK BUTTON
        self.back_btn = ctk.CTkButton(
            self.card,
            text="Back",
            fg_color="transparent",
            text_color="#374151",
            hover=False,
            width=280,
        )
        self.back_btn.place(x=20, y=180)
