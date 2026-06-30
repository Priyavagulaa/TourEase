import tkinter as tk
from tkinter import ttk, messagebox
# Ensure your local db.py file is in the same directory
from db import get_connection


class WeatherWindow:

    def __init__(self, root):
        self.root = root
        self.root.title("TourEase - Weather Management")

        # Professional geometry instead of jarring hardcoded full-screen sizes
        self.root.attributes("-fullscreen", True)
        self.root.resizable(True, True)
        self.root.configure(bg="#F8FAFC")  # Clean, modern off-white background

        # ================= Modern Style Configurations =================
        self.style = ttk.Style()
        self.style.theme_use("clam")

        # Treeview Styling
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
        self.weatherid = tk.StringVar()
        self.userid = tk.StringVar()
        self.temperature = tk.StringVar()
        self.weathercondition = tk.StringVar()
        self.month = tk.StringVar()

        # ================= Header Banner =================
        title_frame = tk.Frame(self.root, bg="#1E293B", height=70)
        title_frame.pack(fill=tk.X, side=tk.TOP)
        title_frame.pack_propagate(False)

        title = tk.Label(
            title_frame,
            text="WEATHER MANAGEMENT SYSTEM",
            font=("Segoe UI", 18, "bold"),
            bg="#1E293B",
            fg="#F1F5F9",
            anchor="w",
            padx=30
        )
        title.pack(fill=tk.BOTH, expand=True)

        # Main Workspace Wrapper (for responsive expansion)
        main_container = tk.Frame(self.root, bg="#F8FAFC")
        main_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        # ================= Left Control Panel Frame =================
        # FIX: 'width=360' is moved here inside the Frame instantiation
        left_frame = tk.Frame(main_container, bg="white", bd=0, highlightbackground="#E2E8F0", highlightthickness=1,
                              width=360)
        left_frame.config(width=360)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 15))
        left_frame.pack_propagate(False)  # Prevents the frame from collapsing

        # Context Heading Banner inside Left Frame
        form_heading = tk.Label(
            left_frame,
            text="Manage Weather Record",
            font=("Segoe UI", 13, "bold"),
            bg="#38BDF8",
            fg="#0F172A",
            pady=8
        )
        form_heading.pack(fill=tk.X, side=tk.TOP, pady=(0, 15))

        # Scrollable form container inside Left Frame if fields scale up
        form_container = tk.Frame(left_frame, bg="white")
        form_container.pack(fill=tk.BOTH, expand=True, padx=20)

        labels = ["Weather ID", "User ID", "Temperature (°C)", "Weather Condition", "Month"]
        variables = [self.weatherid, self.userid, self.temperature, self.weathercondition, self.month]

        for i in range(len(labels)):
            lbl = tk.Label(form_container, text=labels[i], bg="white", fg="#475569", font=("Segoe UI", 10, "bold"),
                           anchor="w")
            lbl.pack(fill=tk.X, pady=(8, 2))

            # Form fields configured with clean border styling
            entry = tk.Entry(form_container, textvariable=variables[i], font=("Segoe UI", 11), bd=1, relief=tk.SOLID,
                             highlightthickness=0)
            entry.pack(fill=tk.X, ipady=4, pady=(0, 8))

            # Save reference to weather ID field
            if i == 0:
                self.weather_id_entry = entry

        # ================= Action Buttons =================
        btn_container = tk.Frame(left_frame, bg="white", pady=15)
        btn_container.pack(fill=tk.X, side=tk.BOTTOM, padx=20)

        # Sub-grid configuration inside button container
        btn_container.columnconfigure(0, weight=1)
        btn_container.columnconfigure(1, weight=1)

        btn_style = {"font": ("Segoe UI", 10, "bold"), "fg": "white", "relief": tk.FLAT, "activeforeground": "white",
                     "cursor": "hand2"}

        tk.Button(btn_container, text="Add Record", bg="#10B981", activebackground="#059669", command=self.add_weather,
                  **btn_style).grid(row=0, column=0, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Update", bg="#0EA5E9", activebackground="#0284C7", command=self.update_weather,
                  **btn_style).grid(row=0, column=1, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Delete", bg="#EF4444", activebackground="#DC2626", command=self.delete_weather,
                  **btn_style).grid(row=1, column=0, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Clear Fields", bg="#64748B", activebackground="#475569",
                  command=self.clear_fields, **btn_style).grid(row=1, column=1, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Close Application", bg="#0F172A", activebackground="#1E293B",
                  command=self.exit_app, **btn_style).grid(row=2, column=0, columnspan=2, padx=4, pady=(10, 4),
                                                           sticky="nsew", ipady=6)

        # ================= Right Live Data Table Frame =================
        right_frame = tk.Frame(main_container, bg="white", bd=0, highlightbackground="#E2E8F0", highlightthickness=1)
        right_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Interactive Headers
        table_title = tk.Label(right_frame, text="Database Live Records View", font=("Segoe UI", 12, "bold"),
                               bg="#0F172A", fg="white", anchor="w", padx=15, pady=8)
        table_title.pack(fill=tk.X)

        # Scrollbar wrappers
        scrollx = ttk.Scrollbar(right_frame, orient=tk.HORIZONTAL)
        scrolly = ttk.Scrollbar(right_frame, orient=tk.VERTICAL)

        self.weather_table = ttk.Treeview(
            right_frame,
            columns=("WeatherID", "UserID", "Temperature", "WeatherCondition", "Month"),
            xscrollcommand=scrollx.set,
            yscrollcommand=scrolly.set
        )

        scrollx.pack(side=tk.BOTTOM, fill=tk.X)
        scrolly.pack(side=tk.RIGHT, fill=tk.Y)

        scrollx.config(command=self.weather_table.xview)
        scrolly.config(command=self.weather_table.yview)

        self.weather_table.heading("WeatherID", text="Weather ID")
        self.weather_table.heading("UserID", text="User ID")
        self.weather_table.heading("Temperature", text="Temperature")
        self.weather_table.heading("WeatherCondition", text="Condition Status")
        self.weather_table.heading("Month", text="Month Cycle")

        self.weather_table["show"] = "headings"

        self.weather_table.column("WeatherID", width=100, anchor="center")
        self.weather_table.column("UserID", width=100, anchor="center")
        self.weather_table.column("Temperature", width=110, anchor="center")
        self.weather_table.column("WeatherCondition", width=160, anchor="w")
        self.weather_table.column("Month", width=120, anchor="center")

        self.weather_table.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Initialization logic
        self.fetch_data()
        self.weather_table.bind("<ButtonRelease-1>", self.get_cursor)

    # ================= CRUD Controller Logistics =================

    def validate_inputs(self):
        if not self.weatherid.get().strip():
            messagebox.showwarning("Validation Error", "Weather ID is a required unique key field.")
            return False
        return True

    def add_weather(self):
        if not self.validate_inputs():
            return
        try:
            conn = get_connection()
            cursor = conn.cursor()
            query = """INSERT INTO Weather (WeatherID, UserID, Temperature, WeatherCondition, Month)
                       VALUES (%s, %s, %s, %s, %s)"""
            values = (self.weatherid.get(), self.userid.get(), self.temperature.get(), self.weathercondition.get(),
                      self.month.get())
            cursor.execute(query, values)
            conn.commit()
            cursor.close()
            conn.close()

            messagebox.showinfo("Success", "Weather Record Added Successfully")
            self.fetch_data()
            self.clear_fields()
        except Exception as e:
            messagebox.showerror("Database Error", f"An error occurred: {str(e)}")

    def update_weather(self):
        if not self.validate_inputs():
            return
        try:
            conn = get_connection()
            cursor = conn.cursor()
            query = """UPDATE Weather \
                       SET UserID=%s, \
                           Temperature=%s, \
                           WeatherCondition=%s, \
                           Month=%s \
                       WHERE WeatherID = %s"""
            values = (self.userid.get(), self.temperature.get(), self.weathercondition.get(), self.month.get(),
                      self.weatherid.get())
            cursor.execute(query, values)
            conn.commit()
            cursor.close()
            conn.close()

            messagebox.showinfo("Success", "Weather Record Updated Successfully")
            self.fetch_data()
            self.clear_fields()
        except Exception as e:
            messagebox.showerror("Database Error", f"An error occurred: {str(e)}")

    def delete_weather(self):
        if not self.validate_inputs():
            return
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this record?"):
            try:
                conn = get_connection()
                cursor = conn.cursor()
                query = "DELETE FROM Weather WHERE WeatherID = %s"
                cursor.execute(query, (self.weatherid.get(),))
                conn.commit()
                cursor.close()
                conn.close()

                messagebox.showinfo("Deleted", "Weather Record Deleted Successfully")
                self.fetch_data()
                self.clear_fields()
            except Exception as e:
                messagebox.showerror("Database Error", f"An error occurred: {str(e)}")

    def clear_fields(self):
        self.weatherid.set("")
        self.userid.set("")
        self.temperature.set("")
        self.weathercondition.set("")
        self.month.set("")

    def fetch_data(self):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM Weather")
            rows = cursor.fetchall()

            # Clear treeview gracefully
            self.weather_table.delete(*self.weather_table.get_children())

            if rows:
                for row in rows:
                    self.weather_table.insert("", tk.END, values=row)
            cursor.close()
            conn.close()
        except Exception as e:
            print(f"Fetch Error: {e}")

    def get_cursor(self, event=""):
        cursor_row = self.weather_table.focus()
        contents = self.weather_table.item(cursor_row)
        row = contents["values"]

        if row:
            self.weatherid.set(row[0])
            self.userid.set(row[1])
            self.temperature.set(row[2])
            self.weathercondition.set(row[3])
            self.month.set(row[4])

    def exit_app(self):
        if messagebox.askyesno("Exit Systems", "Are you sure you want to exit?"):
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    obj = WeatherWindow(root)
    root.mainloop()