import tkinter as tk
from tkinter import ttk, messagebox
# Ensure your local db.py file is in the same directory
from db import get_connection

# ================= Color Palette =================
BG_MAIN = "#F4F7FB"
HEADER_BG = "#123B6D"
HEADER_FG = "#FFFFFF"

CARD_BG = "#FFFFFF"
CARD_BORDER = "#D6E4F0"
ACCENT = "#2E86DE"
TEXT_DARK = "#2C3E50"

ENTRY_BG = "#F8FAFC"
ENTRY_BORDER = "#CBD5E1"

ROW_LIGHT = "#FFFFFF"
ROW_ALT = "#EAF2FB"
ROW_SELECTED = "#D0E4FF"

BTN_ADD, BTN_ADD_HOVER = "#27AE60", "#1E8449"
BTN_UPDATE, BTN_UPDATE_HOVER = "#2E86DE", "#1B4F72"
BTN_DELETE, BTN_DELETE_HOVER = "#E74C3C", "#C0392B"
BTN_CLEAR, BTN_CLEAR_HOVER = "#F39C12", "#CA8A04"
BTN_EXIT, BTN_EXIT_HOVER = "#7F8C8D", "#566573"

FONT_FAMILY = "Segoe UI"


class DestinationWindow:

    def __init__(self, root):
        self.root = root
        self.root.title("TourEase - Destination Management")

        # Responsive default geometry layout to prevent multi-screen visual breakage
        self.root.attributes("-fullscreen", True)
        self.root.resizable(True, True)
        self.root.configure(bg=BG_MAIN)

        # ================= Title Bar =================
        header = tk.Frame(self.root, bg=HEADER_BG, height=70)
        header.pack(fill=tk.X, side=tk.TOP)
        header.pack_propagate(False)

        tk.Label(
            header,
            text="🗺️  DESTINATION MANAGEMENT",
            font=(FONT_FAMILY, 18, "bold"),
            bg=HEADER_BG,
            fg=HEADER_FG,
        ).pack(side=tk.LEFT, padx=25, pady=16)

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
        exit_btn.pack(side=tk.RIGHT, padx=25, pady=18)
        self._add_hover(exit_btn, BTN_EXIT, BTN_EXIT_HOVER)

        # ================= Variables =================
        self.destination_id = tk.StringVar()
        self.user_id = tk.StringVar()
        self.place_name = tk.StringVar()
        self.city = tk.StringVar()
        self.country = tk.StringVar()
        self.description = tk.StringVar()
        self.popularity = tk.StringVar()
        self.category = tk.StringVar()

        # Main Layout Container
        main_container = tk.Frame(self.root, bg=BG_MAIN)
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # ================= Left Form Card Frame =================
        left_frame = tk.Frame(main_container, bg=CARD_BG, bd=0, highlightbackground=CARD_BORDER, highlightthickness=1,
                              width=380)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 15))
        left_frame.pack_propagate(False)

        tk.Label(
            left_frame,
            text="🌟  Destination Details",
            font=(FONT_FAMILY, 13, "bold"),
            bg=CARD_BG,
            fg=ACCENT,
            anchor="w"
        ).pack(fill=tk.X, padx=20, pady=(15, 5))

        tk.Frame(left_frame, bg=CARD_BORDER, height=1).pack(fill=tk.X, padx=20, pady=(0, 10))

        # Input fields scrolling wrapper
        form_container = tk.Frame(left_frame, bg=CARD_BG)
        form_container.pack(fill=tk.BOTH, expand=True, padx=20)

        labels = ["Destination ID", "User ID", "Place Name", "City", "Country", "Description", "Popularity Score",
                  "Category"]
        variables = [self.destination_id, self.user_id, self.place_name, self.city, self.country, self.description,
                     self.popularity, self.category]

        for i in range(len(labels)):
            lbl = tk.Label(form_container, text=labels[i], bg=CARD_BG, fg=TEXT_DARK, font=(FONT_FAMILY, 9, "bold"),
                           anchor="w")
            lbl.pack(fill=tk.X, pady=(2, 1))

            entry = tk.Entry(
                form_container,
                textvariable=variables[i],
                font=(FONT_FAMILY, 10),
                bg=ENTRY_BG,
                fg=TEXT_DARK,
                relief=tk.SOLID,
                bd=1,
                highlightthickness=0
            )
            entry.pack(fill=tk.X, ipady=3, pady=(0, 4))

        # ================= Control Buttons =================
        btn_frame = tk.Frame(left_frame, bg=CARD_BG, pady=10)
        btn_frame.pack(fill=tk.X, side=tk.BOTTOM, padx=20)

        btn_frame.columnconfigure(0, weight=1)
        btn_frame.columnconfigure(1, weight=1)

        button_specs = [
            ("➕  Add", BTN_ADD, BTN_ADD_HOVER, self.add_destination, 0, 0),
            ("✏️  Update", BTN_UPDATE, BTN_UPDATE_HOVER, self.update_destination, 0, 1),
            ("🗑️  Delete", BTN_DELETE, BTN_DELETE_HOVER, self.delete_destination, 1, 0),
            ("🔄  Clear", BTN_CLEAR, BTN_CLEAR_HOVER, self.clear_fields, 1, 1),
        ]

        for text, color, hover, cmd, r, c in button_specs:
            b = tk.Button(
                btn_frame,
                text=text,
                font=(FONT_FAMILY, 9, "bold"),
                bg=color,
                fg="white",
                relief=tk.FLAT,
                cursor="hand2",
                activebackground=hover,
                activeforeground="white",
                bd=0,
                command=cmd
            )
            b.grid(row=r, column=c, padx=4, pady=4, sticky="nsew", ipady=5)
            self._add_hover(b, color, hover)

        # ================= Right Table Card Frame =================
        right_frame = tk.Frame(main_container, bg=CARD_BG, bd=0, highlightbackground=CARD_BORDER, highlightthickness=1)
        right_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        tk.Label(
            right_frame,
            text="📍  All Destinations",
            font=(FONT_FAMILY, 13, "bold"),
            bg=CARD_BG,
            fg=ACCENT,
            anchor="w"
        ).pack(fill=tk.X, padx=15, pady=(15, 5))

        tk.Frame(right_frame, bg=CARD_BORDER, height=1).pack(fill=tk.X, padx=15, pady=(0, 10))

        # Table Wrapper
        table_frame = tk.Frame(right_frame, bg=CARD_BG)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))

        self._style_treeview()

        scroll_x = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=tk.VERTICAL)

        self.destination_table = ttk.Treeview(
            table_frame,
            columns=("DestinationID", "UserID", "PlaceName", "City", "Country", "Description", "PopularityScore",
                     "Category"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set,
            style="TourEase.Treeview"
        )

        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)

        scroll_x.config(command=self.destination_table.xview)
        scroll_y.config(command=self.destination_table.yview)

        self.destination_table.heading("DestinationID", text="Dest ID")
        self.destination_table.heading("UserID", text="User ID")
        self.destination_table.heading("PlaceName", text="Place Name")
        self.destination_table.heading("City", text="City")
        self.destination_table.heading("Country", text="Country")
        self.destination_table.heading("Description", text="Description")
        self.destination_table.heading("PopularityScore", text="Popularity")
        self.destination_table.heading("Category", text="Category")

        self.destination_table["show"] = "headings"

        self.destination_table.column("DestinationID", width=70, anchor="center")
        self.destination_table.column("UserID", width=70, anchor="center")
        self.destination_table.column("PlaceName", width=120, anchor="w")
        self.destination_table.column("City", width=90, anchor="w")
        self.destination_table.column("Country", width=90, anchor="w")
        self.destination_table.column("Description", width=140, anchor="w")
        self.destination_table.column("PopularityScore", width=80, anchor="center")
        self.destination_table.column("Category", width=100, anchor="center")

        self.destination_table.tag_configure("evenrow", background=ROW_LIGHT)
        self.destination_table.tag_configure("oddrow", background=ROW_ALT)

        self.destination_table.pack(fill=tk.BOTH, expand=True)

        # Initialize data loading
        self.fetch_data()
        self.destination_table.bind("<ButtonRelease-1>", self.get_cursor)

    # ================= Styling Helpers =================

    def _style_treeview(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TourEase.Treeview",
            background=ROW_LIGHT,
            fieldbackground=ROW_LIGHT,
            foreground=TEXT_DARK,
            rowheight=28,
            font=(FONT_FAMILY, 10),
            borderwidth=0
        )

        style.configure(
            "TourEase.Treeview.Heading",
            background=ACCENT,
            foreground="white",
            font=(FONT_FAMILY, 10, "bold"),
            relief=tk.FLAT,
            padding=6
        )

        style.map(
            "TourEase.Treeview",
            background=[("selected", ROW_SELECTED)],
            foreground=[("selected", TEXT_DARK)]
        )

        style.map(
            "TourEase.Treeview.Heading",
            background=[("active", "#256AAE")]
        )

    def _add_hover(self, widget, normal_color, hover_color):
        widget.bind("<Enter>", lambda e: widget.config(bg=hover_color))
        widget.bind("<Leave>", lambda e: widget.config(bg=normal_color))

    # ================= Navigation =================

    def go_back(self):
        if messagebox.askyesno("Exit Confirmation", "Are you sure you want to close this module?"):
            self.root.destroy()

    # ================= CRUD Controller Logistics =================

    def add_destination(self):
        if not self.destination_id.get().strip():
            messagebox.showwarning("Validation Error", "Destination ID is a required field.")
            return

        conn = get_connection()
        if conn is None:
            messagebox.showerror("Error", "Database connection failed")
            return

        try:
            cursor = conn.cursor()
            query = """INSERT INTO Destinations (DestinationID, UserID, PlaceName, City, Country, Description, \
                                                 PopularityScore, Category)
                       VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
            values = (self.destination_id.get(), self.user_id.get(), self.place_name.get(), self.city.get(),
                      self.country.get(), self.description.get(), self.popularity.get(), self.category.get())

            cursor.execute(query, values)
            conn.commit()
            cursor.close()
            conn.close()

            messagebox.showinfo("Success", "Destination Added Successfully")
            self.fetch_data()
            self.clear_fields()
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    def update_destination(self):
        if not self.destination_id.get().strip():
            messagebox.showwarning("Validation Error", "Please select a destination entry to modify.")
            return

        conn = get_connection()
        if conn is None:
            messagebox.showerror("Error", "Database connection failed")
            return

        try:
            cursor = conn.cursor()
            query = """UPDATE Destinations \
                       SET UserID=%s, \
                           PlaceName=%s, \
                           City=%s, \
                           Country=%s, \
                           Description=%s, \
                           PopularityScore=%s, \
                           Category=%s
                       WHERE DestinationID = %s"""
            values = (self.user_id.get(), self.place_name.get(), self.city.get(), self.country.get(),
                      self.description.get(), self.popularity.get(), self.category.get(), self.destination_id.get())

            cursor.execute(query, values)
            conn.commit()
            cursor.close()
            conn.close()

            messagebox.showinfo("Success", "Destination Updated Successfully")
            self.fetch_data()
            self.clear_fields()
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    def delete_destination(self):
        if not self.destination_id.get().strip():
            messagebox.showwarning("Selection Error", "Please highlight the destination to delete.")
            return

        if messagebox.askyesno("Confirm Delete", "Are you sure you want to completely delete this entry?"):
            conn = get_connection()
            if conn is None:
                messagebox.showerror("Error", "Database connection failed")
                return

            try:
                cursor = conn.cursor()
                query = "DELETE FROM Destinations WHERE DestinationID=%s"
                cursor.execute(query, (self.destination_id.get(),))
                conn.commit()
                cursor.close()
                conn.close()

                messagebox.showinfo("Deleted", "Destination Deleted Successfully")
                self.fetch_data()
                self.clear_fields()
            except Exception as e:
                messagebox.showerror("Database Error", str(e))

    def clear_fields(self):
        self.destination_id.set("")
        self.user_id.set("")
        self.place_name.set("")
        self.city.set("")
        self.country.set("")
        self.description.set("")
        self.popularity.set("")
        self.category.set("")

    def fetch_data(self):
        conn = get_connection()
        if conn is None:
            return

        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM Destinations")
            rows = cursor.fetchall()

            self.destination_table.delete(*self.destination_table.get_children())

            for i, row in enumerate(rows):
                tag = "evenrow" if i % 2 == 0 else "oddrow"
                self.destination_table.insert("", tk.END, values=row, tags=(tag,))

            cursor.close()
            conn.close()
        except Exception as e:
            print(f"Data Connection Fetch Error: {e}")

    def get_cursor(self, event=""):
        cursor_row = self.destination_table.focus()
        contents = self.destination_table.item(cursor_row)
        row = contents["values"]

        if row:
            self.destination_id.set(row[0])
            self.user_id.set(row[1])
            self.place_name.set(row[2])
            self.city.set(row[3])
            self.country.set(row[4])
            self.description.set(row[5])
            self.popularity.set(row[6])
            self.category.set(row[7])


if __name__ == "__main__":
    root = tk.Tk()
    obj = DestinationWindow(root)
    root.mainloop()