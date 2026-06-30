import tkinter as tk

from users import UsersWindow
from destinations import DestinationWindow
from hotels import HotelsWindow
from transport import TransportWindow
from packages import PackagesWindow
from reviews import ReviewsWindow
from weather import WeatherWindow
from budget import BudgetWindow
from wishlist import WishlistWindow


# ================= Color Palette =================
# (Matches wishlist.py / destinations.py for a consistent app feel)

BG_MAIN = "#F4F7FB"
HEADER_BG = "#123B6D"
HEADER_FG = "#FFFFFF"
HEADER_SUBTITLE = "#AFC9E8"

TEXT_DARK = "#2C3E50"

BTN_EXIT, BTN_EXIT_HOVER = "#7F8C8D", "#566573"

FONT_FAMILY = "Segoe UI"

# Each dashboard tile gets its own accent + hover color so the grid reads
# as a set of distinct destinations rather than a wall of identical buttons.
TILES = [
    ("👤  Users", "#2E86DE", "#1B4F72", "open_users"),
    ("🗺️  Destinations", "#16A085", "#0E6655", "open_destinations"),
    ("🏨  Hotels", "#8E44AD", "#6C3483", "open_hotels"),
    ("🚗  Transport", "#2980B9", "#1F618D", "open_transport"),
    ("📦  Packages", "#D35400", "#A04000", "open_packages"),
    ("⭐  Reviews", "#F39C12", "#CA8A04", "open_reviews"),
    ("☀️  Weather", "#27AE60", "#1E8449", "open_weather"),
    ("📋  Wishlist", "#E74C3C", "#C0392B", "open_wishlist"),
    ("💰  Budget", "#34495E", "#212F3C", "open_budget"),
]


class Dashboard:

    def __init__(self):

        self.root = tk.Tk()
        self.root.title("TourEase Dashboard")
        self.root.attributes("-fullscreen", True)
        self.root.configure(bg=BG_MAIN)

        # ================= Header =================

        header = tk.Frame(self.root, bg=HEADER_BG)
        header.pack(fill=tk.X)

        tk.Label(
            header,
            text="🌍  TOUREASE DASHBOARD",
            font=(FONT_FAMILY, 24, "bold"),
            bg=HEADER_BG,
            fg=HEADER_FG,
            pady=(18)
        ).pack()

        tk.Label(
            header,
            text="Welcome to TourEase Tourism Management System",
            font=(FONT_FAMILY, 12),
            bg=HEADER_BG,
            fg=HEADER_SUBTITLE,

        ).pack(pady=(0,18))

        # ================= Tile Grid =================

        grid_wrapper = tk.Frame(self.root, bg=BG_MAIN)
        grid_wrapper.pack(expand=True)

        btn_frame = tk.Frame(grid_wrapper, bg=BG_MAIN)
        btn_frame.pack(pady=30)

        handlers = {
            "open_users": self.open_users,
            "open_destinations": self.open_destinations,
            "open_hotels": self.open_hotels,
            "open_transport": self.open_transport,
            "open_packages": self.open_packages,
            "open_reviews": self.open_reviews,
            "open_weather": self.open_weather,
            "open_wishlist": self.open_wishlist,
            "open_budget": self.open_budget,
        }

        row = 0
        col = 0

        for text, color, hover, handler_key in TILES:

            b = tk.Button(
                btn_frame,
                text=text,
                width=22,
                height=3,
                bg=color,
                fg="white",
                font=(FONT_FAMILY, 12, "bold"),
                relief=tk.FLAT,
                cursor="hand2",
                bd=0,
                activebackground=hover,
                activeforeground="white",
                command=handlers[handler_key]
            )

            b.grid(row=row, column=col, padx=14, pady=14)
            self._add_hover(b, color, hover)

            col += 1
            if col > 2:
                col = 0
                row += 1

        # ================= Logout =================

        logout_btn = tk.Button(
            self.root,
            text="🚪  Logout",
            width=22,
            bg=BTN_EXIT,
            fg="white",
            font=(FONT_FAMILY, 11, "bold"),
            relief=tk.FLAT,
            cursor="hand2",
            bd=0,
            pady=8,
            activebackground=BTN_EXIT_HOVER,
            activeforeground="white",
            command=self.logout
        )
        logout_btn.pack(pady=20)
        self._add_hover(logout_btn, BTN_EXIT, BTN_EXIT_HOVER)

        self.root.mainloop()

    # ================= Styling Helpers =================

    def _add_hover(self, widget, normal_color, hover_color):

        widget.bind("<Enter>", lambda e: widget.config(bg=hover_color))
        widget.bind("<Leave>", lambda e: widget.config(bg=normal_color))

    # ================= Open Windows =================

    def open_users(self):

        window = tk.Toplevel(self.root)

        UsersWindow(window)

    def open_destinations(self):

        window = tk.Toplevel(self.root)

        DestinationWindow(window)

    def open_hotels(self):

        window = tk.Toplevel(self.root)

        HotelsWindow(window)

    def open_transport(self):

        window = tk.Toplevel(self.root)

        TransportWindow(window)

    def open_packages(self):

        window = tk.Toplevel(self.root)

        PackagesWindow(window)

    def open_reviews(self):

        window = tk.Toplevel(self.root)

        ReviewsWindow(window)

    def open_weather(self):

        window = tk.Toplevel(self.root)

        WeatherWindow(window)

    def open_budget(self):

        window = tk.Toplevel(self.root)

        BudgetWindow(window)

    def open_wishlist(self):

        window = tk.Toplevel(self.root)

        WishlistWindow(window)

    # ================= Logout =================

    def logout(self):

        self.root.destroy()

        from login import LoginWindow

        LoginWindow().run()


if __name__ == "__main__":

    Dashboard()
