import tkinter as tk
from tkinter import ttk, messagebox
from db import get_connection


# ---------------------------------------------------------------------------
# Color palette / theme constants
# ---------------------------------------------------------------------------
COLOR_BG = "#F4F6FA"          # app background
COLOR_HEADER = "#0B3D91"      # header bar
COLOR_HEADER_TEXT = "#FFFFFF"
COLOR_CARD = "#FFFFFF"        # form card background
COLOR_BORDER = "#E1E5EC"
COLOR_TEXT = "#1F2937"
COLOR_SUBTEXT = "#6B7280"

COLOR_ADD = "#2E7D32"          # green
COLOR_ADD_HOVER = "#276A2A"
COLOR_UPDATE = "#1565C0"       # blue
COLOR_UPDATE_HOVER = "#11539E"
COLOR_DELETE = "#C62828"       # red
COLOR_DELETE_HOVER = "#A82121"
COLOR_SEARCH = "#6A1B9A"       # purple
COLOR_SEARCH_HOVER = "#591670"
COLOR_CLEAR = "#616161"        # gray
COLOR_CLEAR_HOVER = "#4E4E4E"
COLOR_EXIT = "#37474F"         # slate
COLOR_EXIT_HOVER = "#28333A"

FONT_FAMILY = "Segoe UI"


class RoundButton(tk.Button):
    """A tk.Button with simple hover-color feedback."""

    def __init__(self, master, bg, hover_bg, fg="white", **kwargs):
        super().__init__(
            master,
            bg=bg,
            fg=fg,
            activebackground=hover_bg,
            activeforeground=fg,
            relief="flat",
            bd=0,
            cursor="hand2",
            font=(FONT_FAMILY, 10, "bold"),
            padx=14,
            pady=8,
            **kwargs,
        )
        self._bg = bg
        self._hover_bg = hover_bg
        self.bind("<Enter>", lambda e: self.config(bg=self._hover_bg))
        self.bind("<Leave>", lambda e: self.config(bg=self._bg))


class UsersWindow:
    def __init__(self, root=None):
        self.win = tk.Toplevel(root) if root is not None else tk.Toplevel()
        self.win.title("Users Management")
        self.win.attributes("-fullscreen", True)
        self.win.minsize(860, 560)
        self.win.configure(bg=COLOR_BG)

        self.status_var = tk.StringVar(value="Ready")

        self._build_header()
        self._build_form_card()
        self._build_button_bar()
        self._build_table()
        self._build_status_bar()

        self.load_users()

    # ------------------------------------------------------------------
    # UI construction
    # ------------------------------------------------------------------
    def _build_header(self):
        header = tk.Frame(self.win, bg=COLOR_HEADER, height=70)
        header.pack(fill="x", side="top")

        tk.Label(
            header,
            text="👤  Users Management",
            font=(FONT_FAMILY, 18, "bold"),
            bg=COLOR_HEADER,
            fg=COLOR_HEADER_TEXT,
        ).pack(side="left", padx=24, pady=14)

        tk.Label(
            header,
            text="Add, update, search and remove system users",
            font=(FONT_FAMILY, 10),
            bg=COLOR_HEADER,
            fg="#CBD8F2",
        ).pack(side="left", pady=14)

    def _build_form_card(self):
        outer = tk.Frame(self.win, bg=COLOR_BG)
        outer.pack(fill="x", padx=20, pady=(16, 8))

        card = tk.Frame(
            outer, bg=COLOR_CARD, highlightbackground=COLOR_BORDER,
            highlightthickness=1,
        )
        card.pack(fill="x")

        form = tk.Frame(card, bg=COLOR_CARD)
        form.pack(fill="x", padx=20, pady=16)

        for col in range(4):
            form.grid_columnconfigure(col, weight=1)

        self.user_id = self._add_field(form, "User ID", 0, 0, readonly=True)
        self.name = self._add_field(form, "Name *", 0, 1)
        self.email = self._add_field(form, "Email", 0, 2)
        self.phone = self._add_field(form, "Phone No", 1, 0)
        self.address = self._add_field(form, "Address", 1, 1, colspan=2)

    def _add_field(self, parent, label_text, row, col, colspan=1, readonly=False):
        wrapper = tk.Frame(parent, bg=COLOR_CARD)
        wrapper.grid(row=row, column=col, columnspan=colspan, sticky="ew",
                     padx=10, pady=8)

        tk.Label(
            wrapper, text=label_text, font=(FONT_FAMILY, 9, "bold"),
            bg=COLOR_CARD, fg=COLOR_SUBTEXT, anchor="w",
        ).pack(fill="x")

        entry = tk.Entry(
            wrapper, font=(FONT_FAMILY, 11),
            relief="flat", highlightthickness=1,
            highlightbackground=COLOR_BORDER, highlightcolor=COLOR_UPDATE,
            bg="#F9FAFB" if readonly else "white",
        )
        entry.pack(fill="x", ipady=5)
        if readonly:
            entry.configure(state="readonly", readonlybackground="#F0F2F5")
        return entry

    def _build_button_bar(self):
        bar = tk.Frame(self.win, bg=COLOR_BG)
        bar.pack(fill="x", padx=20, pady=(4, 12))

        RoundButton(bar, COLOR_ADD, COLOR_ADD_HOVER, text="➕ Add",
                    command=self.add_user).pack(side="left", padx=(0, 8))
        RoundButton(bar, COLOR_UPDATE, COLOR_UPDATE_HOVER, text="✎ Update",
                    command=self.update_user).pack(side="left", padx=8)
        RoundButton(bar, COLOR_DELETE, COLOR_DELETE_HOVER, text="🗑 Delete",
                    command=self.delete_user).pack(side="left", padx=8)
        RoundButton(bar, COLOR_SEARCH, COLOR_SEARCH_HOVER, text="🔍 Search",
                    command=self.search_user).pack(side="left", padx=8)
        RoundButton(bar, COLOR_CLEAR, COLOR_CLEAR_HOVER, text="✕ Clear",
                    command=self.clear_fields).pack(side="left", padx=8)
        RoundButton(bar, COLOR_EXIT, COLOR_EXIT_HOVER, text="Exit",
                    command=self.exit_window).pack(side="right")

    def _build_table(self):
        outer = tk.Frame(self.win, bg=COLOR_BG)
        outer.pack(fill="both", expand=True, padx=20, pady=(0, 8))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Users.Treeview",
            background="white",
            fieldbackground="white",
            foreground=COLOR_TEXT,
            rowheight=30,
            font=(FONT_FAMILY, 10),
            borderwidth=0,
        )
        style.configure(
            "Users.Treeview.Heading",
            background=COLOR_HEADER,
            foreground="white",
            font=(FONT_FAMILY, 10, "bold"),
            relief="flat",
        )
        style.map("Users.Treeview.Heading", background=[("active", COLOR_HEADER)])
        style.map(
            "Users.Treeview",
            background=[("selected", "#BBD6FF")],
            foreground=[("selected", COLOR_TEXT)],
        )

        columns = ("UserID", "Name", "Email", "PhoneNo", "Address")
        self.tree = ttk.Treeview(
            outer, columns=columns, show="headings", style="Users.Treeview",
        )
        headings = {
            "UserID": "User ID", "Name": "Name", "Email": "Email",
            "PhoneNo": "Phone No", "Address": "Address",
        }
        widths = {"UserID": 80, "Name": 160, "Email": 200, "PhoneNo": 130, "Address": 260}
        for col in columns:
            self.tree.heading(col, text=headings[col])
            self.tree.column(col, width=widths[col], anchor="w")

        vsb = ttk.Scrollbar(outer, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)

        self.tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")

        self.tree.tag_configure("oddrow", background="#F7F9FC")
        self.tree.tag_configure("evenrow", background="white")

        self.tree.bind("<<TreeviewSelect>>", self.fill_fields)

    def _build_status_bar(self):
        bar = tk.Frame(self.win, bg="#E9ECF2", height=28)
        bar.pack(fill="x", side="bottom")
        tk.Label(
            bar, textvariable=self.status_var, bg="#E9ECF2", fg=COLOR_SUBTEXT,
            font=(FONT_FAMILY, 9), anchor="w",
        ).pack(side="left", padx=14, pady=4)

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------
    def _set_status(self, message):
        self.status_var.set(message)

    def get_form_data(self):
        return (
            self.user_id.get().strip(),
            self.name.get().strip(),
            self.email.get().strip(),
            self.phone.get().strip(),
            self.address.get().strip(),
        )

    def _set_user_id_field(self, value):
        self.user_id.configure(state="normal")
        self.user_id.delete(0, tk.END)
        self.user_id.insert(0, value)
        self.user_id.configure(state="readonly")

    # ------------------------------------------------------------------
    # CRUD operations
    # ------------------------------------------------------------------
    def add_user(self):
        _, name, email, phone, address = self.get_form_data()
        if not name:
            messagebox.showerror("Error", "Name is required")
            return

        conn = get_connection()
        if conn is None:
            messagebox.showerror("Error", "Database connection failed")
            return

        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users (Name, Email, PhoneNo, Address) VALUES (%s, %s, %s, %s)",
                (name, email, phone, address),
            )
            conn.commit()
        finally:
            cursor.close()
            conn.close()

        messagebox.showinfo("Success", "User added successfully")
        self._set_status(f"Added user '{name}'")
        self.load_users()
        self.clear_fields()

    def update_user(self):
        user_id, name, email, phone, address = self.get_form_data()
        if not user_id:
            messagebox.showerror("Error", "Select a user from the table first")
            return
        if not name:
            messagebox.showerror("Error", "Name is required")
            return

        conn = get_connection()
        if conn is None:
            messagebox.showerror("Error", "Database connection failed")
            return

        try:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE users SET Name=%s, Email=%s, PhoneNo=%s, Address=%s WHERE UserID=%s",
                (name, email, phone, address, user_id),
            )
            conn.commit()
        finally:
            cursor.close()
            conn.close()

        messagebox.showinfo("Success", "User updated successfully")
        self._set_status(f"Updated user #{user_id}")
        self.load_users()
        self.clear_fields()

    def delete_user(self):
        user_id = self.user_id.get().strip()
        if not user_id:
            messagebox.showerror("Error", "Select a user from the table first")
            return

        if not messagebox.askyesno("Confirm Delete", f"Delete user #{user_id}? This cannot be undone."):
            return

        conn = get_connection()
        if conn is None:
            messagebox.showerror("Error", "Database connection failed")
            return

        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM users WHERE UserID=%s", (user_id,))
            conn.commit()
        finally:
            cursor.close()
            conn.close()

        messagebox.showinfo("Success", "User deleted successfully")
        self._set_status(f"Deleted user #{user_id}")
        self.load_users()
        self.clear_fields()

    def search_user(self):
        keyword = self.name.get().strip()

        conn = get_connection()
        if conn is None:
            messagebox.showerror("Error", "Database connection failed")
            return

        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE Name LIKE %s", (f"%{keyword}%",))
            rows = cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

        self._populate_table(rows)
        self._set_status(f"Found {len(rows)} result(s) for '{keyword}'" if keyword
                          else f"Showing all {len(rows)} user(s)")

    def load_users(self):
        conn = get_connection()
        if conn is None:
            messagebox.showerror("Error", "Database connection failed")
            return

        try:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users")
            rows = cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

        self._populate_table(rows)
        self._set_status(f"{len(rows)} user(s) loaded")

    def _populate_table(self, rows):
        self.tree.delete(*self.tree.get_children())
        for i, row in enumerate(rows):
            tag = "evenrow" if i % 2 == 0 else "oddrow"
            self.tree.insert("", "end", values=row, tags=(tag,))

    def clear_fields(self):
        self._set_user_id_field("")
        self.name.delete(0, tk.END)
        self.email.delete(0, tk.END)
        self.phone.delete(0, tk.END)
        self.address.delete(0, tk.END)

    def fill_fields(self, event=None):
        selected = self.tree.focus()
        if not selected:
            return
        values = self.tree.item(selected, "values")
        if not values:
            return

        self.clear_fields()
        self._set_user_id_field(values[0])
        self.name.insert(0, values[1])
        self.email.insert(0, values[2])
        self.phone.insert(0, values[3])
        self.address.insert(0, values[4])

    def exit_window(self):
        self.win.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    UsersWindow(root)
    root.mainloop()