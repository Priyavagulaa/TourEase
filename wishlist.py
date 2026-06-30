import tkinter as tk
from tkinter import ttk, messagebox
from db import get_connection


# ================= Color Palette =================

BG_MAIN = "#F4F7FB"        # soft app background
HEADER_BG = "#123B6D"      # deep navy header
HEADER_FG = "#FFFFFF"

CARD_BG = "#FFFFFF"
CARD_BORDER = "#D6E4F0"
ACCENT = "#2E86DE"         # sky blue accent
TEXT_DARK = "#2C3E50"
TEXT_MUTED = "#7F8C8D"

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


class WishlistWindow:

    def __init__(self, root):

        self.root = root
        self.root.title("TourEase - Wishlist")
        self.root.attributes("-fullscreen", True)
        self.root.configure(bg=BG_MAIN)

        # ================= Variables =================

        self.wishlistid = tk.StringVar()
        self.userid = tk.StringVar()
        self.placename = tk.StringVar()
        self.status = tk.StringVar()

        # ================= Title Bar =================

        header = tk.Frame(self.root, bg=HEADER_BG)
        header.pack(fill=tk.X)

        tk.Label(
            header,
            text="📋  WISHLIST MANAGEMENT",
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

        # ================= Left Card =================

        left = tk.Frame(
            self.root,
            bg=CARD_BG,
            highlightbackground=CARD_BORDER,
            highlightthickness=1,
            bd=0
        )
        left.place(x=25, y=85, width=360, height=520)

        tk.Label(
            left,
            text="🌟  Wishlist Details",
            font=(FONT_FAMILY, 15, "bold"),
            bg=CARD_BG,
            fg=ACCENT
        ).pack(pady=(20, 5))

        tk.Frame(left, bg=CARD_BORDER, height=1).pack(fill=tk.X, padx=20, pady=(0, 15))

        labels = ["Wishlist ID", "User ID", "Place Name", "Status"]
        variables = [self.wishlistid, self.userid, self.placename, self.status]

        for label_text, var in zip(labels, variables):

            tk.Label(
                left,
                text=label_text,
                bg=CARD_BG,
                fg=TEXT_DARK,
                font=(FONT_FAMILY, 10, "bold"),
                anchor="w"
            ).pack(fill=tk.X, padx=30, pady=(6, 2))

            entry = tk.Entry(
                left,
                textvariable=var,
                width=30,
                font=(FONT_FAMILY, 11),
                bg=ENTRY_BG,
                fg=TEXT_DARK,
                relief=tk.FLAT,
                highlightthickness=1,
                highlightbackground=ENTRY_BORDER,
                highlightcolor=ACCENT,
                insertbackground=TEXT_DARK
            )
            entry.pack(padx=30, pady=(0, 4), ipady=5, fill=tk.X)

        # ================= Buttons =================

        btn = tk.Frame(left, bg=CARD_BG)
        btn.pack(pady=25)

        button_specs = [
            ("➕  Add", BTN_ADD, BTN_ADD_HOVER, self.add_wishlist, 0, 0),
            ("✏️  Update", BTN_UPDATE, BTN_UPDATE_HOVER, self.update_wishlist, 0, 1),
            ("🗑️  Delete", BTN_DELETE, BTN_DELETE_HOVER, self.delete_wishlist, 1, 0),
            ("🔄  Clear", BTN_CLEAR, BTN_CLEAR_HOVER, self.clear_fields, 1, 1),
        ]

        for text, color, hover, cmd, r, c in button_specs:
            b = tk.Button(
                btn,
                text=text,
                width=12,
                font=(FONT_FAMILY, 10, "bold"),
                bg=color,
                fg="white",
                relief=tk.FLAT,
                cursor="hand2",
                activebackground=hover,
                activeforeground="white",
                bd=0,
                pady=6,
                command=cmd
            )
            b.grid(row=r, column=c, padx=8, pady=8)
            self._add_hover(b, color, hover)

        # ================= Right Card =================

        right = tk.Frame(
            self.root,
            bg=CARD_BG,
            highlightbackground=CARD_BORDER,
            highlightthickness=1,
            bd=0
        )
        right.place(x=405, y=85, width=610, height=520)

        tk.Label(
            right,
            text="📍  Your Wishlist Items",
            font=(FONT_FAMILY, 15, "bold"),
            bg=CARD_BG,
            fg=ACCENT
        ).pack(pady=(20, 5), anchor="w", padx=20)

        tk.Frame(right, bg=CARD_BORDER, height=1).pack(fill=tk.X, padx=20, pady=(0, 10))

        table_frame = tk.Frame(right, bg=CARD_BG)
        table_frame.pack(fill=tk.BOTH, expand=1, padx=20, pady=(0, 20))

        self._style_treeview()

        scrollx = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL)
        scrolly = ttk.Scrollbar(table_frame, orient=tk.VERTICAL)

        self.wishlist_table = ttk.Treeview(
            table_frame,
            columns=("WishlistID", "UserID", "PlaceName", "Status"),
            xscrollcommand=scrollx.set,
            yscrollcommand=scrolly.set,
            style="TourEase.Treeview"
        )

        scrollx.pack(side=tk.BOTTOM, fill=tk.X)
        scrolly.pack(side=tk.RIGHT, fill=tk.Y)

        scrollx.config(command=self.wishlist_table.xview)
        scrolly.config(command=self.wishlist_table.yview)

        self.wishlist_table.heading("WishlistID", text="Wishlist ID")
        self.wishlist_table.heading("UserID", text="User ID")
        self.wishlist_table.heading("PlaceName", text="Place Name")
        self.wishlist_table.heading("Status", text="Status")

        self.wishlist_table["show"] = "headings"

        self.wishlist_table.column("WishlistID", width=100, anchor="center")
        self.wishlist_table.column("UserID", width=100, anchor="center")
        self.wishlist_table.column("PlaceName", width=220, anchor="w")
        self.wishlist_table.column("Status", width=150, anchor="center")

        self.wishlist_table.tag_configure("evenrow", background=ROW_LIGHT)
        self.wishlist_table.tag_configure("oddrow", background=ROW_ALT)

        self.wishlist_table.pack(fill=tk.BOTH, expand=1)

        self.fetch_data()

        self.wishlist_table.bind("<ButtonRelease-1>", self.get_cursor)

    # ================= Styling Helpers =================

    def _style_treeview(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TourEase.Treeview",
            background=ROW_LIGHT,
            fieldbackground=ROW_LIGHT,
            foreground=TEXT_DARK,
            rowheight=30,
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
        self.root.destroy()

    # ================= CRUD Functions =================

    def add_wishlist(self):

        if not self.userid.get() or not self.placename.get():
            messagebox.showerror("Error", "User ID and Place Name are required")
            return

        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()

            query = """
                    INSERT INTO Wishlist
                        (WishlistID, UserID, DestinationName, Status)
                    VALUES (%s, %s, %s, %s)
                    """

            values = (
                self.wishlistid.get(),
                self.userid.get(),
                self.placename.get(),
                self.status.get()
            )

            cursor.execute(query, values)
            conn.commit()
            cursor.close()

            messagebox.showinfo("Success", "Wishlist Added Successfully")

        except Exception as e:
            messagebox.showerror("Add Failed", str(e))
        finally:
            if conn:
                conn.close()

        self.fetch_data()
        self.clear_fields()

    def update_wishlist(self):

        if not self.wishlistid.get():
            messagebox.showerror("Error", "Select a record from the table first")
            return

        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()

            query = """
                    UPDATE Wishlist
                    SET UserID=%s,
                        DestinationName=%s,
                        Status=%s
                    WHERE WishlistID = %s
                    """

            values = (
                self.userid.get(),
                self.placename.get(),
                self.status.get(),
                self.wishlistid.get()
            )

            cursor.execute(query, values)
            rows_affected = cursor.rowcount
            conn.commit()
            cursor.close()

            if rows_affected == 0:
                messagebox.showwarning(
                    "No Match",
                    "No row matched that Wishlist ID — nothing was updated"
                )
            else:
                messagebox.showinfo("Success", "Wishlist Updated Successfully")

        except Exception as e:
            messagebox.showerror("Update Failed", str(e))
        finally:
            if conn:
                conn.close()

        self.fetch_data()
        self.clear_fields()

    def delete_wishlist(self):

        if not self.wishlistid.get():
            messagebox.showerror("Error", "Select a record from the table first")
            return

        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()

            query = "DELETE FROM Wishlist WHERE WishlistID = %s"

            cursor.execute(query, (self.wishlistid.get(),))
            conn.commit()
            cursor.close()

            messagebox.showinfo("Deleted", "Wishlist Deleted Successfully")

        except Exception as e:
            messagebox.showerror("Delete Failed", str(e))
        finally:
            if conn:
                conn.close()

        self.fetch_data()
        self.clear_fields()

    def clear_fields(self):

        self.wishlistid.set("")
        self.userid.set("")
        self.placename.set("")
        self.status.set("")

    def fetch_data(self):

        conn = None
        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute("SELECT * FROM Wishlist")
            rows = cursor.fetchall()

            self.wishlist_table.delete(*self.wishlist_table.get_children())

            for i, row in enumerate(rows):
                tag = "evenrow" if i % 2 == 0 else "oddrow"
                self.wishlist_table.insert("", tk.END, values=row, tags=(tag,))

            cursor.close()

        except Exception as e:
            messagebox.showerror("Fetch Failed", str(e))
        finally:
            if conn:
                conn.close()

    def get_cursor(self, event=""):

        cursor_row = self.wishlist_table.focus()

        contents = self.wishlist_table.item(cursor_row)

        row = contents["values"]

        if row:
            self.wishlistid.set(row[0])
            self.userid.set(row[1])
            self.placename.set(row[2])


if __name__ == "__main__":

    root = tk.Tk()

    obj = WishlistWindow(root)

    root.mainloop()