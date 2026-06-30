import tkinter as tk
from tkinter import ttk, messagebox
# Ensure your local db.py file is in the same directory
from db import get_connection


class TransportWindow:

    def __init__(self, root):
        self.root = root
        self.root.title("TourEase - Transport Management")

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
        self.transportid = tk.StringVar()
        self.userid = tk.StringVar()
        self.transporttype = tk.StringVar()
        self.fare = tk.StringVar()
        self.duration = tk.StringVar()

        # ================= Header Banner =================
        title_frame = tk.Frame(self.root, bg="#1E293B", height=70)
        title_frame.pack(fill=tk.X, side=tk.TOP)
        title_frame.pack_propagate(False)

        title = tk.Label(
            title_frame,
            text="TRANSPORTATION MANAGEMENT",
            font=("Segoe UI", 18, "bold"),
            bg="#1E293B",
            fg="#F1F5F9",
            anchor="w",
            padx=30
        )
        title.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)

        # Top Right Exit Navigation Button inside Header Area
        tk.Button(
            title_frame,
            text="⏴ Exit Module",
            font=("Segoe UI", 10, "bold"),
            bg="#EF4444",
            activebackground="#DC2626",
            fg="white",
            activeforeground="white",
            relief=tk.FLAT,
            cursor="hand2",
            padx=15,
            command=self.go_back
        ).pack(side=tk.RIGHT, padx=20, pady=18)

        # Main Workspace Container
        main_container = tk.Frame(self.root, bg="#F8FAFC")
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # ================= Left Control Panel Frame =================
        # FIX: width=360 is declared inside Frame creation instead of .pack()
        left_frame = tk.Frame(main_container, bg="white", bd=0, highlightbackground="#E2E8F0", highlightthickness=1,
                              width=360)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 15))
        left_frame.pack_propagate(False)

        # Context Heading Banner inside Left Panel Frame
        form_heading = tk.Label(
            left_frame,
            text="Log Logistics Data",
            font=("Segoe UI", 13, "bold"),
            bg="#38BDF8",
            fg="#0F172A",
            pady=8
        )
        form_heading.pack(fill=tk.X, side=tk.TOP, pady=(0, 15))

        # Input fields wrapper
        form_container = tk.Frame(left_frame, bg="white")
        form_container.pack(fill=tk.BOTH, expand=True, padx=20)

        labels = ["Transport ID (Auto-Generated)", "User ID", "Transport Type", "Fare Price ($)", "Duration (Minutes)"]
        variables = [self.transportid, self.userid, self.transporttype, self.fare, self.duration]

        for i in range(len(labels)):
            lbl = tk.Label(form_container, text=labels[i], bg="white", fg="#475569", font=("Segoe UI", 10, "bold"),
                           anchor="w")
            lbl.pack(fill=tk.X, pady=(6, 2))

            entry = tk.Entry(form_container, textvariable=variables[i], font=("Segoe UI", 11), bd=1, relief=tk.SOLID)
            entry.pack(fill=tk.X, ipady=4, pady=(0, 6))

            # Read-only configuration for unique auto-increment structural components
            if i == 0:
                entry.config(state="readonly", readonlybackground="#F1F5F9")

        # ================= Action Buttons Layout =================
        btn_container = tk.Frame(left_frame, bg="white", pady=15)
        btn_container.pack(fill=tk.X, side=tk.BOTTOM, padx=20)

        btn_container.columnconfigure(0, weight=1)
        btn_container.columnconfigure(1, weight=1)

        btn_style = {"font": ("Segoe UI", 10, "bold"), "fg": "white", "relief": tk.FLAT, "activeforeground": "white",
                     "cursor": "hand2"}

        tk.Button(btn_container, text="Add Log", bg="#10B981", activebackground="#059669", command=self.add_transport,
                  **btn_style).grid(row=0, column=0, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Update", bg="#0EA5E9", activebackground="#0284C7", command=self.update_transport,
                  **btn_style).grid(row=0, column=1, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Delete Log", bg="#EF4444", activebackground="#DC2626",
                  command=self.delete_transport, **btn_style).grid(row=1, column=0, padx=4, pady=4, sticky="nsew",
                                                                   ipady=6)
        tk.Button(btn_container, text="Clear Canvas", bg="#64748B", activebackground="#475569",
                  command=self.clear_fields, **btn_style).grid(row=1, column=1, padx=4, pady=4, sticky="nsew", ipady=6)

        # ================= Right Live Data Table Frame =================
        right_frame = tk.Frame(main_container, bg="white", bd=0, highlightbackground="#E2E8F0", highlightthickness=1)
        right_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        table_title = tk.Label(right_frame, text="Active Database Transit Fleet Logistics",
                               font=("Segoe UI", 12, "bold"), bg="#0F172A", fg="white", anchor="w", padx=15, pady=8)
        table_title.pack(fill=tk.X)

        # Scrollbar Config
        scrollx = ttk.Scrollbar(right_frame, orient=tk.HORIZONTAL)
        scrolly = ttk.Scrollbar(right_frame, orient=tk.VERTICAL)

        self.transport_table = ttk.Treeview(
            right_frame,
            columns=("TransportID", "UserID", "TransportType", "Fare", "Duration"),
            xscrollcommand=scrollx.set,
            yscrollcommand=scrolly.set
        )

        scrollx.pack(side=tk.BOTTOM, fill=tk.X)
        scrolly.pack(side=tk.RIGHT, fill=tk.Y)

        scrollx.config(command=self.transport_table.xview)
        scrolly.config(command=self.transport_table.yview)

        self.transport_table.heading("TransportID", text="Transport ID")
        self.transport_table.heading("UserID", text="User ID")
        self.transport_table.heading("TransportType", text="Transit Category Type")
        self.transport_table.heading("Fare", text="Fare Cost")
        self.transport_table.heading("Duration", text="Duration Metrics")

        self.transport_table["show"] = "headings"

        self.transport_table.column("TransportID", width=100, anchor="center")
        self.transport_table.column("UserID", width=90, anchor="center")
        self.transport_table.column("TransportType", width=180, anchor="w")
        self.transport_table.column("Fare", width=100, anchor="center")
        self.transport_table.column("Duration", width=110, anchor="center")

        self.transport_table.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Execute Initial Records Initialization Check
        self.fetch_data()
        self.transport_table.bind("<ButtonRelease-1>", self.get_cursor)

    # ================= Module Navigation Routing =================

    def go_back(self):
        if messagebox.askyesno("Exit Confirmation", "Are you sure you want to close this module?"):
            self.root.destroy()

    # ================= CRUD Operations Management =================

    def add_transport(self):
        if not self.userid.get().strip() or not self.transporttype.get().strip():
            messagebox.showerror("Validation Error", "User ID and Transport Type are required parameters.")
            return

        conn = get_connection()
        cursor = conn.cursor()
        query = """INSERT INTO Transport (UserID, TransportType, Fare, Duration) \
                   VALUES (%s, %s, %s, %s)"""
        values = (self.userid.get(), self.transporttype.get(), self.fare.get(), self.duration.get())

        try:
            cursor.execute(query, values)
            conn.commit()
            messagebox.showinfo("Success", "Transport Record Logged Successfully")
            self.fetch_data()
            self.clear_fields()
        except Exception as e:
            messagebox.showerror("Database Execution Error", str(e))
        finally:
            cursor.close()
            conn.close()

    def update_transport(self):
        if not self.transportid.get():
            messagebox.showerror("Selection Error",
                                 "Please select a specific active entry from the table map to modify.")
            return

        conn = get_connection()
        cursor = conn.cursor()
        query = """UPDATE Transport \
                   SET UserID=%s, \
                       TransportType=%s, \
                       Fare=%s, \
                       Duration=%s \
                   WHERE TransportID = %s"""
        values = (self.userid.get(), self.transporttype.get(), self.fare.get(), self.duration.get(),
                  self.transportid.get())

        try:
            cursor.execute(query, values)
            conn.commit()
            messagebox.showinfo("Success", "Transport Entry Reorganized Successfully")
            self.fetch_data()
            self.clear_fields()
        except Exception as e:
            messagebox.showerror("Database Execution Error", str(e))
        finally:
            cursor.close()
            conn.close()

    def delete_transport(self):
        if not self.transportid.get():
            messagebox.showerror("Selection Error", "Please highlight the targeting node from the table to drop.")
            return

        if messagebox.askyesno("Drop Authorization", "Do you completely verify dropping this transit record row?"):
            conn = get_connection()
            cursor = conn.cursor()
            query = "DELETE FROM Transport WHERE TransportID = %s"

            try:
                cursor.execute(query, (self.transportid.get(),))
                conn.commit()
                messagebox.showinfo("Deleted", "Transport Log Dropped Successfully")
                self.fetch_data()
                self.clear_fields()
            except Exception as e:
                messagebox.showerror("Database Execution Error", str(e))
            finally:
                cursor.close()
                conn.close()

    def clear_fields(self):
        self.transportid.set("")
        self.userid.set("")
        self.transporttype.set("")
        self.fare.set("")
        self.duration.set("")

    def fetch_data(self):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM Transport")
            rows = cursor.fetchall()

            self.transport_table.delete(*self.transport_table.get_children())

            if rows:
                for row in rows:
                    self.transport_table.insert("", tk.END, values=row)
            cursor.close()
            conn.close()
        except Exception as e:
            print(f"Data Connection Fetch Error: {e}")

    def get_cursor(self, event=""):
        cursor_row = self.transport_table.focus()
        contents = self.transport_table.item(cursor_row)
        row = contents["values"]

        if row:
            self.transportid.set(row[0])
            self.userid.set(row[1])
            self.transporttype.set(row[2])
            self.fare.set(row[3])
            self.duration.set(row[4])


if __name__ == "__main__":
    root = tk.Tk()
    obj = TransportWindow(root)
    root.mainloop()