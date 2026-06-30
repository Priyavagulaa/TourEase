import os
import tkinter as tk
from tkinter import messagebox
from db import get_connection
from PIL import Image, ImageTk  # Requires: pip install Pillow

# ================= Brand UI Theme Palette =================
BG_MAIN = "#F8FAFC"          # Light clean slate canvas
CARD_BG = "#FFFFFF"          # White container card background
CARD_BORDER = "#E2E8F0"      # Muted grey container borders

TEXT_DARK = "#0F172A"        # Slate Dark primary text
TEXT_MUTED = "#64748B"       # Secondary labels accent grey

# Exact color codes matching the TourEase logo elements
COLOR_PRIMARY = "#25526C"    # Dark Teal text tone ("Tour")
COLOR_ACCENT = "#1EA1B0"     # Bright Teal accent tone ("Ease")

BTN_PRIMARY = "#1EA1B0"
BTN_PRIMARY_HOVER = "#16828E"
BTN_SECONDARY = "#64748B"
BTN_SECONDARY_HOVER = "#475569"
BTN_DANGER = "#EF4444"
BTN_DANGER_HOVER = "#DC2626"

FONT_FAMILY = "Segoe UI"

# Resolve the logo path relative to THIS file, so it loads correctly
# no matter what folder you launch the app from.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_PATH = os.path.join(BASE_DIR, "1000048892.png")


class LoginWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("TourEase - Core Authentication")
        self.root.attributes("-fullscreen", True)
        self.root.configure(bg=BG_MAIN)
        self.root.resizable(False, False)

        # ================= Master Split Workspace Frame =================
        # Creates a side-by-side display framework to structure components gracefully
        master_container = tk.Frame(self.root, bg=BG_MAIN)
        master_container.pack(fill=tk.BOTH, expand=True)

        master_container.columnconfigure(0, weight=1)  # Left Panel Layout
        master_container.columnconfigure(1, weight=1)  # Right Panel Layout

        # ================= Left Column: Interactive Branding Display =================
        left_banner_frame = tk.Frame(master_container, bg=BG_MAIN)
        left_banner_frame.grid(row=0, column=0, sticky="nsew", padx=40, pady=40)

        # Load and dynamically clean your brand asset logo seamlessly
        try:
            script_dir = os.path.dirname(os.path.abspath(__file__))
            image_path = os.path.join(script_dir, "logo.png.png")  # Use your exact file name

            original_img = Image.open(image_path)
            resized_img = original_img.resize((450, 450), Image.Resampling.LANCZOS)

            self.logo_photo = ImageTk.PhotoImage(resized_img)

            logo_label = tk.Label(
                left_banner_frame,
                image=self.logo_photo,
                bg=BG_MAIN
            )
            logo_label.pack(expand=True, pady=(100,0))

        except Exception as e:
            print("Logo Error:", e)


        except Exception as e:
            tk.Label(
                left_banner_frame,
                text="TourEase",
                font=("Segoe UI", 38, "bold"),
                fg=COLOR_PRIMARY,
                bg=BG_MAIN
            ).pack(expand=True)

            print("Logo Error:", e)
        except Exception as e:
            # Elegant text-fallback safety system block if your resource path changes
            print(f"[TourEase] Logo failed to load from '{LOGO_PATH}': {e}")
            fallback_frame = tk.Frame(left_banner_frame, bg=BG_MAIN)
            fallback_frame.pack(expand=True)
            tk.Label(fallback_frame, text="🌎 TourEase", font=(FONT_FAMILY, 38, "bold"), fg=COLOR_PRIMARY, bg=BG_MAIN).pack()
            tk.Label(fallback_frame, text="Your Journey, Simplified.", font=(FONT_FAMILY, 14, "italic"), fg=COLOR_ACCENT, bg=BG_MAIN).pack(pady=5)

        # ================= Right Column: Structured Login Card Terminal =================
        right_panel_frame = tk.Frame(master_container, bg=BG_MAIN)
        right_panel_frame.grid(row=0, column=1, sticky="nsew")

        # Centralizes a floating authentication container inside the right coordinate field
        auth_center_wrapper = tk.Frame(right_panel_frame, bg=BG_MAIN)
        auth_center_wrapper.pack(expand=True)

        login_card = tk.Frame(
            auth_center_wrapper,
            bg=CARD_BG,
            bd=0,
            highlightbackground=CARD_BORDER,
            highlightthickness=1,
            padx=40,
            pady=40
        )
        login_card.pack()

        # Component Title Headers Setup
        tk.Label(
            login_card,
            text="Welcome Back",
            font=(FONT_FAMILY, 20, "bold"),
            bg=CARD_BG,
            fg=TEXT_DARK
        ).pack(anchor="w")

        tk.Label(
            login_card,
            text="Please authenticate into system control panel to manage vectors.",
            font=(FONT_FAMILY, 9),
            bg=CARD_BG,
            fg=TEXT_MUTED
        ).pack(anchor="w", pady=(0, 25))

        # --- Username Input Matrix Box Block ---
        tk.Label(login_card, text="USERNAME / AGENT ID", bg=CARD_BG, fg=TEXT_MUTED, font=(FONT_FAMILY, 8, "bold")).pack(anchor="w", pady=(5, 2))
        self.username_entry = tk.Entry(
            login_card,
            font=(FONT_FAMILY, 11),
            bg=CARD_BG,
            fg=TEXT_DARK,
            relief=tk.SOLID,
            bd=1,
            width=32,
            highlightthickness=0
        )
        self.username_entry.pack(ipady=6, pady=(0, 15))
        self.username_entry.focus_set()

        # --- Password Input Matrix Box Block ---
        tk.Label(login_card, text="ACCESS ACCOUNT PASSWORD", bg=CARD_BG, fg=TEXT_MUTED, font=(FONT_FAMILY, 8, "bold")).pack(anchor="w", pady=(5, 2))
        self.password_entry = tk.Entry(
            login_card,
            show="*",
            font=(FONT_FAMILY, 11),
            bg=CARD_BG,
            fg=TEXT_DARK,
            relief=tk.SOLID,
            bd=1,
            width=32,
            highlightthickness=0
        )
        self.password_entry.pack(ipady=6, pady=(0, 25))

        # ================= Interactive Button Action Directives Matrix =================
        self.btn_login = tk.Button(
            login_card,
            text="Secure Sign In",
            font=(FONT_FAMILY, 11, "bold"),
            bg=BTN_PRIMARY,
            fg="white",
            relief=tk.FLAT,
            cursor="hand2",
            activebackground=BTN_PRIMARY_HOVER,
            activeforeground="white",
            command=self.login
        )
        self.btn_login.pack(fill=tk.X, ipady=8, pady=5)
        self._add_hover_effect(self.btn_login, BTN_PRIMARY, BTN_PRIMARY_HOVER)

        self.btn_recom = tk.Button(
            login_card,
            text="📋 Client Recommendation Engine",
            font=(FONT_FAMILY, 10, "bold"),
            bg=BTN_SECONDARY,
            fg="white",
            relief=tk.FLAT,
            cursor="hand2",
            activebackground=BTN_SECONDARY_HOVER,
            activeforeground="white",
            command=self.open_recommendation
        )
        self.btn_recom.pack(fill=tk.X, ipady=6, pady=(5, 15))
        self._add_hover_effect(self.btn_recom, BTN_SECONDARY, BTN_SECONDARY_HOVER)

        # Subtle thin graphic separator divider row
        tk.Frame(login_card, bg=CARD_BORDER, height=1).pack(fill=tk.X, pady=15)

        self.btn_exit = tk.Button(
            login_card,
            text="Shutdown System Portal",
            font=(FONT_FAMILY, 9, "bold"),
            bg=BTN_DANGER,
            fg="white",
            relief=tk.FLAT,
            cursor="hand2",
            activebackground=BTN_DANGER_HOVER,
            activeforeground="white",
            command=self.root.destroy
        )
        self.btn_exit.pack(fill=tk.X, ipady=5)
        self._add_hover_effect(self.btn_exit, BTN_DANGER, BTN_DANGER_HOVER)

    # ================= Functional Utility Helpers Engine =================

    def _add_hover_effect(self, button_widget, normal_color, hover_color):
        button_widget.bind("<Enter>", lambda e: button_widget.config(bg=hover_color))
        button_widget.bind("<Leave>", lambda e: button_widget.config(bg=normal_color))

    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not password:
            messagebox.showerror(
                "Validation Error",
                "Please enter both username and password."
            )
            return

        # List of allowed users
        users = [
            "Rahul",
            "Priya",
            "Arun",
            "Keerthi",
            "Suresh",
            "Kumar",
            "Anitha",
            "Vijay",
            "Darshan"
        ]

        if username in users:
            expected_password = username + "@123"

            if password == expected_password:
                messagebox.showinfo("Success", f"Welcome {username}!")

                self.root.destroy()

                from dashboard import Dashboard
                Dashboard()
            else:
                messagebox.showerror("Login Failed", "Incorrect Password.")
        else:
            messagebox.showerror("Login Failed", "Username does not exist.")
    def open_recommendation(self):
        from recommendation import RecommendationWindow
        # Instantiates the target client engine class natively
        RecommendationWindow()

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = LoginWindow()
    app.run()
