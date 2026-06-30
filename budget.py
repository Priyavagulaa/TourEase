import tkinter as tk
from tkinter import messagebox


# ================= Color Palette =================
# (Matches wishlist.py / destinations.py / dashboard.py for app-wide consistency)

BG_MAIN = "#F4F7FB"
HEADER_BG = "#123B6D"
HEADER_FG = "#FFFFFF"

CARD_BG = "#FFFFFF"
CARD_BORDER = "#D6E4F0"
ACCENT = "#2E86DE"
TEXT_DARK = "#2C3E50"

ENTRY_BG = "#F8FAFC"
ENTRY_BORDER = "#CBD5E1"

BTN_CALC, BTN_CALC_HOVER = "#27AE60", "#1E8449"
BTN_CLEAR, BTN_CLEAR_HOVER = "#F39C12", "#CA8A04"
BTN_EXIT, BTN_EXIT_HOVER = "#7F8C8D", "#566573"

# Result tiers get their own soft background + accent so the verdict is
# readable at a glance instead of just changing one label's text color.
TIER_BUDGET = ("#EAFBF1", "#1E8449", "🎉 Budget Trip!",
               "Your estimated cost is economical and suitable for low-cost travel.")
TIER_STANDARD = ("#EAF2FB", "#1B4F72", "😊 Standard Trip!",
                  "Your budget is moderate and provides a comfortable travel experience.")
TIER_LUXURY = ("#F5EEFB", "#6C3483", "✨ Luxury Trip!",
               "Your estimated budget is high and suitable for premium travel experiences.")

FONT_FAMILY = "Segoe UI"


class BudgetWindow:

    def __init__(self, root):

        self.root = root
        self.root.title("TourEase - Budget Planner")
        self.root.attributes("-fullscreen", True)
        self.root.configure(bg=BG_MAIN)

        # ================= Variables =================

        self.hotel = tk.StringVar()
        self.transport = tk.StringVar()
        self.food = tk.StringVar()
        self.entryfee = tk.StringVar()

        # ================= Title Bar =================

        header = tk.Frame(self.root, bg=HEADER_BG)
        header.pack(fill=tk.X)

        tk.Label(
            header,
            text="💰  BUDGET PLANNER",
            font=(FONT_FAMILY, 22, "bold"),
            bg=HEADER_BG,
            fg=HEADER_FG,
            pady=16
        ).pack(side=tk.LEFT, padx=25)

        exit_btn = tk.Button(
            header,
            text="✖  Exit",
            width=10,
            font=(FONT_FAMILY, 10, "bold"),
            bg=BTN_EXIT,
            fg="white",
            relief=tk.FLAT,
            cursor="hand2",
            activebackground=BTN_EXIT_HOVER,
            activeforeground="white",
            command=self.go_back
        )
        exit_btn.pack(side=tk.RIGHT, padx=25)
        self._add_hover(exit_btn, BTN_EXIT, BTN_EXIT_HOVER)

        # ================= Main Card =================

        frame = tk.Frame(
            self.root,
            bg=CARD_BG,
            highlightbackground=CARD_BORDER,
            highlightthickness=1,
            bd=0
        )
        frame.place(relx=0.5, y=85, width=480, height=560, anchor="n")

        tk.Label(
            frame,
            text="🧾  Enter Trip Expenses",
            font=(FONT_FAMILY, 15, "bold"),
            bg=CARD_BG,
            fg=ACCENT
        ).pack(pady=(20, 5))

        tk.Frame(frame, bg=CARD_BORDER, height=1).pack(fill=tk.X, padx=30, pady=(0, 15))

        labels = ["Hotel Cost", "Transport Cost", "Food Cost", "Entry Fee"]
        variables = [self.hotel, self.transport, self.food, self.entryfee]

        for label_text, var in zip(labels, variables):

            tk.Label(
                frame,
                text=label_text,
                bg=CARD_BG,
                fg=TEXT_DARK,
                font=(FONT_FAMILY, 10, "bold"),
                anchor="w"
            ).pack(fill=tk.X, padx=40, pady=(6, 2))

            tk.Entry(
                frame,
                textvariable=var,
                font=(FONT_FAMILY, 11),
                bg=ENTRY_BG,
                fg=TEXT_DARK,
                relief=tk.FLAT,
                highlightthickness=1,
                highlightbackground=ENTRY_BORDER,
                highlightcolor=ACCENT,
                insertbackground=TEXT_DARK
            ).pack(padx=40, pady=(0, 4), ipady=5, fill=tk.X)

        # ================= Buttons =================

        btn_frame = tk.Frame(frame, bg=CARD_BG)
        btn_frame.pack(pady=20)

        calc_btn = tk.Button(
            btn_frame,
            text="🧮  Calculate",
            width=13,
            font=(FONT_FAMILY, 10, "bold"),
            bg=BTN_CALC,
            fg="white",
            relief=tk.FLAT,
            cursor="hand2",
            bd=0,
            pady=6,
            activebackground=BTN_CALC_HOVER,
            activeforeground="white",
            command=self.calculate_budget
        )
        calc_btn.grid(row=0, column=0, padx=8)
        self._add_hover(calc_btn, BTN_CALC, BTN_CALC_HOVER)

        clear_btn = tk.Button(
            btn_frame,
            text="🔄  Clear",
            width=13,
            font=(FONT_FAMILY, 10, "bold"),
            bg=BTN_CLEAR,
            fg="white",
            relief=tk.FLAT,
            cursor="hand2",
            bd=0,
            pady=6,
            activebackground=BTN_CLEAR_HOVER,
            activeforeground="white",
            command=self.clear_fields
        )
        clear_btn.grid(row=0, column=1, padx=8)
        self._add_hover(clear_btn, BTN_CLEAR, BTN_CLEAR_HOVER)

        # ================= Result Panel =================

        self.result_panel = tk.Frame(frame, bg="#EAF2FB", highlightthickness=0)
        self.result_panel.pack(padx=30, pady=(10, 20), fill=tk.X)

        self.result = tk.Label(
            self.result_panel,
            text="Total Budget: ₹0",
            font=(FONT_FAMILY, 16, "bold"),
            bg="#EAF2FB",
            fg=ACCENT,
            pady=12
        )
        self.result.pack(fill=tk.X)

        self.description = tk.Label(
            self.result_panel,
            text="Enter your expenses above and tap Calculate to see your trip tier.",
            font=(FONT_FAMILY, 11),
            bg="#EAF2FB",
            fg=TEXT_DARK,
            wraplength=380,
            justify="center",
            pady=(0, 14)
        )
        self.description.pack(fill=tk.X)

    # ================= Styling Helpers =================

    def _add_hover(self, widget, normal_color, hover_color):

        widget.bind("<Enter>", lambda e: widget.config(bg=hover_color))
        widget.bind("<Leave>", lambda e: widget.config(bg=normal_color))

    # ================= Navigation =================

    def go_back(self):
        self.root.destroy()

    # ================= Functions =================

    def calculate_budget(self):

        try:

            hotel = float(self.hotel.get() or 0)
            transport = float(self.transport.get() or 0)
            food = float(self.food.get() or 0)
            entry = float(self.entryfee.get() or 0)

            total = hotel + transport + food + entry

            if total < 5000:
                bg, fg, title, body = TIER_BUDGET
            elif total < 15000:
                bg, fg, title, body = TIER_STANDARD
            else:
                bg, fg, title, body = TIER_LUXURY

            self.result_panel.config(bg=bg)
            self.result.config(
                text=f"Total Budget: ₹{total:,.2f}",
                bg=bg,
                fg=fg
            )
            self.description.config(
                text=f"{title}\n{body}",
                bg=bg
            )

        except ValueError:

            messagebox.showerror(
                "Error",
                "Please enter valid numeric values."
            )

    def clear_fields(self):

        self.hotel.set("")
        self.transport.set("")
        self.food.set("")
        self.entryfee.set("")

        self.result_panel.config(bg="#EAF2FB")
        self.result.config(text="Total Budget: ₹0", bg="#EAF2FB", fg=ACCENT)
        self.description.config(
            text="Enter your expenses above and tap Calculate to see your trip tier.",
            bg="#EAF2FB"
        )


if __name__ == "__main__":

    root = tk.Tk()

    obj = BudgetWindow(root)

    root.mainloop()