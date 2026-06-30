import tkinter as tk
import random
from tkinter import ttk, messagebox

# ================= Brand UI Theme Palette =================
BG_MAIN = "#F8FAFC"
HEADER_BG = "#0F172A"
HEADER_FG = "#F1F5F9"

CARD_BG = "#FFFFFF"
CARD_BORDER = "#E2E8F0"
ACCENT = "#0EA5E9"
TEXT_DARK = "#334155"
TEXT_MUTED = "#64748B"

ENTRY_BG = "#FFFFFF"
ENTRY_BORDER = "#CBD5E1"

BTN_GENERATE, BTN_GEN_HOVER = "#0EA5E9", "#0284C7"
BTN_EXIT, BTN_EXIT_HOVER = "#EF4444", "#DC2626"
BTN_RESET, BTN_RESET_HOVER = "#64748B", "#475569"

FONT_FAMILY = "Segoe UI"


class RecommendationWindow:

    def __init__(self, parent=None):
        if parent:
            self.root = tk.Toplevel(parent)
        else:
            self.root = tk.Tk()

        self.root.title("TourEase - Smart Itinerary Engine")
        self.root.attributes("-fullscreen", True)
        self.root.resizable(True, True)
        self.root.configure(bg=BG_MAIN)

        # ================= Modern Style System =================
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("TCombobox",
                             fieldbackground=ENTRY_BG,
                             background=ENTRY_BG,
                             foreground=TEXT_DARK,
                             arrowcolor=TEXT_DARK,
                             font=(FONT_FAMILY, 10))
        self.style.map("TCombobox", fieldbackground=[('readonly', ENTRY_BG)], foreground=[('readonly', TEXT_DARK)])

        # ================= Header Banner =================
        header = tk.Frame(self.root, bg=HEADER_BG, height=75)
        header.pack(fill=tk.X, side=tk.TOP)
        header.pack_propagate(False)

        title_block = tk.Frame(header, bg=HEADER_BG)
        title_block.pack(side=tk.LEFT, padx=30, pady=12)

        tk.Label(
            title_block,
            text="🧠  SMART TRIP PLANNER ENGINE",
            font=(FONT_FAMILY, 16, "bold"),
            bg=HEADER_BG,
            fg=HEADER_FG,
        ).pack(anchor="w")

        tk.Label(
            title_block,
            text="Automated algorithmic route optimization and itinerary generation",
            font=(FONT_FAMILY, 9),
            bg=HEADER_BG,
            fg="#38BDF8",
        ).pack(anchor="w")

        exit_btn = tk.Button(
            header,
            text="✖ Close Planner",
            font=(FONT_FAMILY, 9, "bold"),
            bg=BTN_EXIT,
            fg="white",
            relief=tk.FLAT,
            cursor="hand2",
            activebackground=BTN_EXIT_HOVER,
            activeforeground="white",
            padx=15,
            pady=4,
            command=self.root.destroy
        )
        exit_btn.pack(side=tk.RIGHT, padx=30, pady=18)

        # Main Split Workspace Container
        main_container = tk.Frame(self.root, bg=BG_MAIN)
        main_container.pack(fill=tk.BOTH, expand=True, padx=25, pady=25)

        # ================= Left Panel Card Frame (Inputs) =================
        left_frame = tk.Frame(main_container, bg=CARD_BG, bd=0, highlightbackground=CARD_BORDER, highlightthickness=1,
                              width=380)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 20))
        left_frame.pack_propagate(False)

        tk.Label(
            left_frame,
            text="⚙️  Target Preferences Input",
            font=(FONT_FAMILY, 13, "bold"),
            bg=CARD_BG,
            fg=TEXT_DARK,
            anchor="w"
        ).pack(fill=tk.X, padx=20, pady=(20, 4))

        tk.Label(
            left_frame,
            text="Configure constraints to feed into recommendations generation matrix.",
            font=(FONT_FAMILY, 9),
            bg=CARD_BG,
            fg=TEXT_MUTED,
            anchor="w"
        ).pack(fill=tk.X, padx=20, pady=(0, 12))

        tk.Frame(left_frame, bg=CARD_BORDER, height=1).pack(fill=tk.X, padx=20, pady=(0, 15))

        fields_container = tk.Frame(left_frame, bg=CARD_BG)
        fields_container.pack(fill=tk.BOTH, expand=True, padx=20)

        # Dropdowns & Entry
        tk.Label(fields_container, text="CORE DESTINATION INTEREST", bg=CARD_BG, fg=TEXT_MUTED,
                 font=(FONT_FAMILY, 8, "bold"), anchor="w").pack(fill=tk.X, pady=(2, 1))
        self.interest = ttk.Combobox(fields_container, state="readonly",
                                     values=["Beaches", "Mountains", "Heritage Places", "Temples", "Sight seeing"])
        self.interest.pack(fill=tk.X, ipady=4, pady=(0, 8))

        tk.Label(fields_container, text="FINANCIAL BUDGET PROFILE", bg=CARD_BG, fg=TEXT_MUTED,
                 font=(FONT_FAMILY, 8, "bold"), anchor="w").pack(fill=tk.X, pady=(4, 1))
        self.budget = ttk.Combobox(fields_container, state="readonly", values=["Friendly", "Standard", "Luxury"])
        self.budget.pack(fill=tk.X, ipady=4, pady=(0, 8))

        tk.Label(fields_container, text="PREFERRED TRANSIT LOGISTICS", bg=CARD_BG, fg=TEXT_MUTED,
                 font=(FONT_FAMILY, 8, "bold"), anchor="w").pack(fill=tk.X, pady=(4, 1))
        self.transport = ttk.Combobox(fields_container, state="readonly", values=["Bus", "Train", "Flight"])
        self.transport.pack(fill=tk.X, ipady=4, pady=(0, 8))

        tk.Label(fields_container, text="TRAVEL WINDOW CALENDAR MONTH", bg=CARD_BG, fg=TEXT_MUTED,
                 font=(FONT_FAMILY, 8, "bold"), anchor="w").pack(fill=tk.X, pady=(4, 1))
        self.month = ttk.Combobox(fields_container, state="readonly", values=[
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December"
        ])
        self.month.pack(fill=tk.X, ipady=4, pady=(0, 8))

        tk.Label(fields_container, text="TARGET TIMELINE DURATION (DAYS)", bg=CARD_BG, fg=TEXT_MUTED,
                 font=(FONT_FAMILY, 8, "bold"), anchor="w").pack(fill=tk.X, pady=(4, 1))
        self.duration = tk.Entry(fields_container, font=(FONT_FAMILY, 10), bg=ENTRY_BG, fg=TEXT_DARK, relief=tk.SOLID,
                                 bd=1, highlightthickness=0)
        self.duration.pack(fill=tk.X, ipady=4, pady=(0, 10))

        # Action Buttons
        btn_action_container = tk.Frame(left_frame, bg=CARD_BG, pady=15)
        btn_action_container.pack(fill=tk.X, side=tk.BOTTOM, padx=20)
        btn_action_container.columnconfigure(0, weight=3)
        btn_action_container.columnconfigure(1, weight=2)

        self.btn_gen = tk.Button(btn_action_container, text="✨ Generate Plan", font=(FONT_FAMILY, 10, "bold"),
                                 bg=BTN_GENERATE, fg="white", relief=tk.FLAT, cursor="hand2",
                                 activebackground=BTN_GEN_HOVER, command=self.generate)
        self.btn_gen.grid(row=0, column=0, padx=(0, 4), pady=4, sticky="nsew", ipady=8)
        self._add_hover_effect(self.btn_gen, BTN_GENERATE, BTN_GEN_HOVER)

        self.btn_rst = tk.Button(btn_action_container, text="🔄 Clear", font=(FONT_FAMILY, 10, "bold"), bg=BTN_RESET,
                                 fg="white", relief=tk.FLAT, cursor="hand2", activebackground=BTN_RESET_HOVER,
                                 command=self.clear_all_inputs)
        self.btn_rst.grid(row=0, column=1, padx=(4, 0), pady=4, sticky="nsew", ipady=8)
        self._add_hover_effect(self.btn_rst, BTN_RESET, BTN_RESET_HOVER)

        # ================= Right Panel Frame (Simple Clean Output View) =================
        right_frame = tk.Frame(main_container, bg=CARD_BG, bd=0, highlightbackground=CARD_BORDER, highlightthickness=1)
        right_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        tk.Label(
            right_frame,
            text="📋  Trip Recommendation",
            font=(FONT_FAMILY, 13, "bold"),
            bg=CARD_BG,
            fg=TEXT_DARK,
            anchor="w"
        ).pack(fill=tk.X, padx=25, pady=(20, 4))

        tk.Label(
            right_frame,
            text="Your generated smart itinerary choices based on selected parameters.",
            font=(FONT_FAMILY, 9),
            bg=CARD_BG,
            fg=TEXT_MUTED,
            anchor="w"
        ).pack(fill=tk.X, padx=25, pady=(0, 12))

        tk.Frame(right_frame, bg=CARD_BORDER, height=1).pack(fill=tk.X, padx=25, pady=(0, 15))

        # Minimal, clean Text area
        self.result = tk.Text(
            right_frame,
            font=(FONT_FAMILY, 11),
            bg="#FAFAFA",  # Soft off-white canvas
            fg=TEXT_DARK,
            relief=tk.FLAT,
            bd=0,
            padx=20,
            pady=20,
            highlightthickness=1,
            highlightbackground=CARD_BORDER
        )
        self.result.pack(fill=tk.BOTH, expand=True, padx=25, pady=(0, 25))

        self.display_canvas_placeholder()

    # ================= Custom Helpers =================

    def _add_hover_effect(self, button_widget, normal_bg, hover_bg):
        button_widget.bind("<Enter>", lambda e: button_widget.config(bg=hover_bg))
        button_widget.bind("<Leave>", lambda e: button_widget.config(bg=normal_bg))

    def display_canvas_placeholder(self):
        self.result.config(state="normal")
        self.result.delete(1.0, tk.END)
        self.result.insert(tk.END,
                           "Your personalized trip recommendations will appear here. Choose options on the left and click 'Generate Plan'.")
        self.result.config(state="disabled")

    def clear_all_inputs(self):
        self.interest.set("")
        self.budget.set("")
        self.transport.set("")
        self.month.set("")
        self.duration.delete(0, tk.END)
        self.display_canvas_placeholder()

    # ================= Recommendation Logic =================

    def generate(self):
        interest = self.interest.get()
        budget = self.budget.get()
        transport = self.transport.get()
        month = self.month.get()
        duration = self.duration.get().strip()

        if not interest or not budget or not transport or not month or not duration:
            messagebox.showerror("Error", "Please complete all preference fields before submitting.")
            return



            # ================= DESTINATION + HOTEL RECOMMENDATION =================

        import random

        # ================= DESTINATION + HOTEL RECOMMENDATION =================

        if interest == "Beaches":

            if budget == "Friendly" and transport == "Bus":
                destination = "Marina Beach"
                hotel = "Marina Residency"

            elif budget == "Standard" and transport == "Train":
                destination = "Varkala Beach"
                hotel = "Varkala Beach Resort"

            elif budget == "Luxury" and transport == "Flight":
                destination = random.choice([
                    "Arambol Beach",
                    "Siloso Beach"
                ])
                hotel = "Sea View Luxury Resort"

            else:
                destination = "Rishikonda Beach"
                hotel = "Rishikonda Beach Hotel"


        elif interest == "Mountains":

            if budget == "Friendly" and transport == "Bus":
                destination = "Ooty"
                hotel = "Hill View Hotel"

            elif budget == "Standard" and transport == "Train":
                destination = "Coorg"
                hotel = "Mountain Peak Resort"

            elif budget == "Luxury" and transport == "Flight":
                destination = random.choice([
                    "Mount Siniolchu",
                    "Dolomites"
                ])
                hotel = "Cloud Nine Luxury Resort"

            else:
                destination = "Manali"
                hotel = "Manali Valley Resort"


        elif interest == "Heritage Places":

            if budget == "Friendly" and transport == "Bus":
                destination = "Mahabalipuram"
                hotel = "Heritage Residency"

            elif budget == "Standard" and transport == "Train":
                destination = "Taj Mahal"
                hotel = "Mughal Palace Hotel"

            elif budget == "Luxury" and transport == "Flight":
                destination = random.choice([
                    "Hampi",
                    "Mysore Palace"
                ])
                hotel = "Royal Heritage Palace"

            else:
                destination = "Ellora Caves"
                hotel = "Ellora Heritage Inn"


        elif interest == "Temples":

            if budget == "Friendly" and transport == "Bus":
                destination = random.choice([
                    "Rameswaram Temple",
                    "Meenakshi Temple"
                ])
                hotel = "Pilgrim Residency"

            elif budget == "Standard" and transport == "Train":
                destination = "Tirupati"
                hotel = "Tirupati Grand Stay"

            elif budget == "Luxury" and transport == "Flight":
                destination = "Golden Temple"
                hotel = "Golden Palace Hotel"

            else:
                destination = "Kashi Vishwanath Temple"
                hotel = "Kashi Spiritual Residency"


        elif interest == "Sight seeing":

            if budget == "Friendly" and transport == "Bus":
                destination = "Kutralam Falls"
                hotel = "Falls View Lodge"

            elif budget == "Standard" and transport == "Train":
                destination = "Taj Mahal"
                hotel = "Agra Tourist Residency"

            elif budget == "Luxury" and transport == "Flight":
                destination = random.choice([
                    "Eiffel Tower",
                    "Singapore Flyer"
                ])
                hotel = "International Luxury Suites"

            else:
                destination = "Jaipur"
                hotel = "Pink City Palace Hotel"

        if budget == "Friendly":
            package = "Economy Package"
        elif budget == "Standard":
            package = "Standard Package"
        else:
            package = "Luxury Package"

        if month in ["June", "July", "August"]:
            weather = "Rainy"
            advice = "Carry Umbrella"
        elif month in ["November", "December", "January"]:
            weather = "Cold"
            advice = "Carry Jackets"
        else:
            weather = "Sunny"
            advice = "Carry Sunscreen"

        self.result.config(state="normal")
        self.result.delete(1.0, tk.END)

        output_report = f"""📍  Destination : {destination}

🏨  Hotel Selection : {hotel}

🎫  Package Level : {package}

⚙️  Transit Mode : {transport}

⏱️  Timeline Duration : {duration} Days ({month})

⛅  Expected Weather : {weather}

🛡️  Travel Advice : {advice}"""

        self.result.insert(tk.END, output_report)
        self.result.config(state="disabled")


if __name__ == "__main__":
    obj = RecommendationWindow()
    obj.root.mainloop()