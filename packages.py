import tkinter as tk
from tkinter import ttk, messagebox
# Ensure your local db.py file is in the same directory
from db import get_connection


class PackagesWindow:

    def __init__(self, root):
        self.root = root
        self.root.title("TourEase - Package Management")


        # Professional geometry instead of jarring hardcoded full-screen sizes
        self.root.attributes("-fullscreen", True)
        self.root.resizable(True, True)
        self.root.configure(bg="#F8FAFC")  # Clean, modern off-white background

        # ================= Modern Style Configurations =================
        self.style = ttk.Style()
        self.style.theme_use("clam")

        # Treeview Custom Layout Styling
        self.style.configure("Treeview",
                             background="#FFFFFF",
                             foreground="#334155",
                             rowheight=28,
                             fieldbackground="#FFFFFF",
                             font=("Segoe UI", 10))
        self.style.configure("Treeview.Heading",
                             background="#0F172A",
                             foreground="white",
                             font=("Segoe UI", 10, "bold"))
        self.style.map("Treeview.Heading", background=[('active', '#1E293B')])
        self.style.map("Treeview", background=[('selected', '#0284C7')])

        # ================= Variables =================
        self.packageid = tk.StringVar()
        self.userid = tk.StringVar()
        self.packagename = tk.StringVar()
        self.duration = tk.StringVar()
        self.price = tk.StringVar()

        # ================= Header Banner =================
        title_frame = tk.Frame(self.root, bg="#1E293B", height=70)
        title_frame.pack(fill=tk.X, side=tk.TOP)
        title_frame.pack_propagate(False)

        title = tk.Label(
            title_frame,
            text="TOURISM PACKAGE MANAGEMENT",
            font=("Segoe UI", 18, "bold"),
            bg="#1E293B",
            fg="#F1F5F9",
            anchor="w",
            padx=30
        )
        title.pack(fill=tk.BOTH, expand=True)

        # Main Workspace Container
        main_container = tk.Frame(self.root, bg="#F8FAFC")
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # ================= Left Control Panel Frame =================
        # FIX: width=360 is moved inside the Frame instantiation to prevent runtime layout errors
        left_frame = tk.Frame(main_container, bg="white", bd=0, highlightbackground="#E2E8F0", highlightthickness=1,
                              width=360)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 15))
        left_frame.pack_propagate(False)

        # Context Heading Banner inside Left Frame
        form_heading = tk.Label(
            left_frame,
            text="Manage Package Details",
            font=("Segoe UI", 13, "bold"),
            bg="#38BDF8",
            fg="#0F172A",
            pady=8
        )
        form_heading.pack(fill=tk.X, side=tk.TOP, pady=(0, 15))

        # Input fields container
        form_container = tk.Frame(left_frame, bg="white")
        form_container.pack(fill=tk.BOTH, expand=True, padx=20)

        labels = ["Package ID", "User ID", "Package Name", "Duration (Days)", "Price ($)"]
        variables = [self.packageid, self.userid, self.packagename, self.duration, self.price]

        for i in range(len(labels)):
            lbl = tk.Label(form_container, text=labels[i], bg="white", fg="#475569", font=("Segoe UI", 10, "bold"),
                           anchor="w")
            lbl.pack(fill=tk.X, pady=(6, 2))

            entry = tk.Entry(form_container, textvariable=variables[i], font=("Segoe UI", 11), bd=1, relief=tk.SOLID)
            entry.pack(fill=tk.X, ipady=4, pady=(0, 6))

            if i == 0:
                self.package_id_entry = entry

        # ================= Action Buttons Layout =================
        btn_container = tk.Frame(left_frame, bg="white", pady=15)
        btn_container.pack(fill=tk.X, side=tk.BOTTOM, padx=20)

        btn_container.columnconfigure(0, weight=1)
        btn_container.columnconfigure(1, weight=1)

        btn_style = {"font": ("Segoe UI", 10, "bold"), "fg": "white", "relief": tk.FLAT, "activeforeground": "white",
                     "cursor": "hand2"}

        tk.Button(btn_container, text="Add Package", bg="#10B981", activebackground="#059669", command=self.add_package,
                  **btn_style).grid(row=0, column=0, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Update", bg="#0EA5E9", activebackground="#0284C7", command=self.update_package,
                  **btn_style).grid(row=0, column=1, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Delete", bg="#EF4444", activebackground="#DC2626", command=self.delete_package,
                  **btn_style).grid(row=1, column=0, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Clear Fields", bg="#64748B", activebackground="#475569",
                  command=self.clear_fields, **btn_style).grid(row=1, column=1, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Close Application", bg="#0F172A", activebackground="#1E293B",
                  command=self.exit_app, **btn_style).grid(row=2, column=0, columnspan=2, padx=4, pady=(10, 4),
                                                           sticky="nsew", ipady=6)

        # ================= Right Live Data Table Frame =================
        right_frame = tk.Frame(main_container, bg="white", bd=0, highlightbackground="#E2E8F0", highlightthickness=1)
        right_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        table_title = tk.Label(right_frame, text="Active Database Holiday Packages", font=("Segoe UI", 12, "bold"),
                               bg="#0F172A", fg="white", anchor="w", padx=15, pady=8)
        table_title.pack(fill=tk.X)

        # Scrollbar Config
        scrollx = ttk.Scrollbar(right_frame, orient=tk.HORIZONTAL)
        scrolly = ttk.Scrollbar(right_frame, orient=tk.VERTICAL)

        self.package_table = ttk.Treeview(
            right_frame,
            columns=("PackageID", "UserID", "PackageName", "Duration", "Price"),
            xscrollcommand=scrollx.set,
            yscrollcommand=scrolly.set
        )

        scrollx.pack(side=tk.BOTTOM, fill=tk.X)
        scrolly.pack(side=tk.RIGHT, fill=tk.Y)

        scrollx.config(command=self.package_table.xview)
        scrolly.config(command=self.package_table.yview)

        self.package_table.heading("PackageID", text="Package ID")
        self.package_table.heading("UserID", text="User ID")
        self.package_table.heading("PackageName", text="Package Catalog Name")
        self.package_table.heading("Duration", text="Duration")
        self.package_table.heading("Price", text="Cost Price")

        self.package_table["show"] = "headings"

        self.package_table.column("PackageID", width=100, anchor="center")
        self.package_table.column("UserID", width=90, anchor="center")
        self.package_table.column("PackageName", width=200, anchor="w")
        self.package_table.column("Duration", width=100, anchor="center")
        self.package_table.column("Price", width=100, anchor="center")

        self.package_table.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Initialize Records
        self.fetch_data()
        self.package_table.bind("<ButtonRelease-1>", self.get_cursor)

    # ================= CRUD Controller Logistics =================

    def validate_inputs(self):
        if not self.packageid.get().strip():
            messagebox.showwarning("Validation Error", "Package ID is required.")
            return False
        return True

    def add_package(self):
        if not self.validate_inputs():
            return
        try:
            conn = get_connection()
            cursor = conn.cursor()
            query = """INSERT INTO Packages (PackageID, UserID, PackageName, Duration, Price)
                       VALUES (%s, %s, %s, %s, %s)"""
            values = (self.packageid.get(), self.userid.get(), self.packagename.get(), self.duration.get(),
                      self.price.get())

            cursor.execute(query, values)
            conn.commit()
            cursor.close()
            conn.close()

            messagebox.showinfo("Success", "Package Added Successfully")
            self.fetch_data()
            self.clear_fields()
        except Exception as e:
            messagebox.showerror("Database Error", f"An error occurred: {str(e)}")

    def update_package(self):
        if not self.validate_inputs():
            return
        try:
            conn = get_connection()
            cursor = conn.cursor()
            query = """UPDATE Packages \
                       SET UserID=%s, \
                           PackageName=%s, \
                           Duration=%s, \
                           Price=%s
                       WHERE PackageID = %s"""
            values = (self.userid.get(), self.packagename.get(), self.duration.get(), self.price.get(),
                      self.packageid.get())

            cursor.execute(query, values)
            conn.commit()
            cursor.close()
            conn.close()

            messagebox.showinfo("Success", "Package Updated Successfully")
            self.fetch_data()
            self.clear_fields()
        except Exception as e:
            messagebox.showerror("Database Error", f"An error occurred: {str(e)}")

    def delete_package(self):
        if not self.validate_inputs():
            return
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this record?"):
            try:
                conn = get_connection()
                cursor = conn.cursor()
                query = "DELETE FROM Packages WHERE PackageID = %s"

                cursor.execute(query, (self.packageid.get(),))
                conn.commit()
                cursor.close()
                conn.close()

                messagebox.showinfo("Deleted", "Package Deleted Successfully")
                self.fetch_data()
                self.clear_fields()
            except Exception as e:
                messagebox.showerror("Database Error", f"An error occurred: {str(e)}")

    def clear_fields(self):
        self.packageid.set("")
        self.userid.set("")
        self.packagename.set("")
        self.duration.set("")
        self.price.set("")

    def fetch_data(self):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM Packages")
            rows = cursor.fetchall()

            self.package_table.delete(*self.package_table.get_children())

            if rows:
                for row in rows:
                    self.package_table.insert("", tk.END, values=row)

            cursor.close()
            conn.close()
        except Exception as e:
            print(f"Fetch Error: {e}")

    def get_cursor(self, event=""):
        cursor_row = self.package_table.focus()
        contents = self.package_table.item(cursor_row)
        row = contents["values"]

        if row:
            self.packageid.set(row[0])
            self.userid.set(row[1])
            self.packagename.set(row[2])
            self.duration.set(row[3])
            self.price.set(row[4])

    def exit_app(self):
        if messagebox.askyesno("Exit Systems", "Are you sure you want to exit?"):
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    obj = PackagesWindow(root)
    root.mainloop()