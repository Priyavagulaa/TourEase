import tkinter as tk
from tkinter import ttk, messagebox
# Ensure your local db.py file is in the same directory
from db import get_connection


class HotelsWindow:

    def __init__(self, root):
        self.root = root
        self.root.title("TourEase - Hotel Management")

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
        self.hotelid = tk.StringVar()
        self.userid = tk.StringVar()
        self.hotelname = tk.StringVar()
        self.address = tk.StringVar()
        self.rating = tk.StringVar()
        self.price = tk.StringVar()
        self.contact = tk.StringVar()

        # ================= Header Banner =================
        title_frame = tk.Frame(self.root, bg="#1E293B", height=70)
        title_frame.pack(fill=tk.X, side=tk.TOP)
        title_frame.pack_propagate(False)

        title = tk.Label(
            title_frame,
            text="HOTEL PROPERTY MANAGEMENT",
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
        # FIX: width=360 is correctly declared inside Frame instantiation
        left_frame = tk.Frame(main_container, bg="white", bd=0, highlightbackground="#E2E8F0", highlightthickness=1,
                              width=360)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 15))
        left_frame.pack_propagate(False)

        # Context Heading Banner inside Left Frame
        form_heading = tk.Label(
            left_frame,
            text="Property Credentials Entry",
            font=("Segoe UI", 13, "bold"),
            bg="#38BDF8",
            fg="#0F172A",
            pady=8
        )
        form_heading.pack(fill=tk.X, side=tk.TOP, pady=(0, 10))

        # Input fields scroll-safe wrapper
        form_container = tk.Frame(left_frame, bg="white")
        form_container.pack(fill=tk.BOTH, expand=True, padx=20)

        labels = [
            "Hotel ID", "User ID", "Hotel Name",
            "Address Location", "Rating (1-5)", "Price Per Day ($)", "Contact Number"
        ]
        variables = [
            self.hotelid, self.userid, self.hotelname,
            self.address, self.rating, self.price, self.contact
        ]

        for i in range(len(labels)):
            lbl = tk.Label(form_container, text=labels[i], bg="white", fg="#475569", font=("Segoe UI", 9, "bold"),
                           anchor="w")
            lbl.pack(fill=tk.X, pady=(3, 1))

            entry = tk.Entry(form_container, textvariable=variables[i], font=("Segoe UI", 10), bd=1, relief=tk.SOLID)
            entry.pack(fill=tk.X, ipady=3, pady=(0, 4))

            if i == 0:
                self.hotel_id_entry = entry

        # ================= Action Buttons Layout =================
        btn_container = tk.Frame(left_frame, bg="white", pady=10)
        btn_container.pack(fill=tk.X, side=tk.BOTTOM, padx=20)

        btn_container.columnconfigure(0, weight=1)
        btn_container.columnconfigure(1, weight=1)

        btn_style = {"font": ("Segoe UI", 10, "bold"), "fg": "white", "relief": tk.FLAT, "activeforeground": "white",
                     "cursor": "hand2"}

        tk.Button(btn_container, text="Add Property", bg="#10B981", activebackground="#059669", command=self.add_hotel,
                  **btn_style).grid(row=0, column=0, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Update Details", bg="#0EA5E9", activebackground="#0284C7",
                  command=self.update_hotel, **btn_style).grid(row=0, column=1, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Delete Entry", bg="#EF4444", activebackground="#DC2626",
                  command=self.delete_hotel, **btn_style).grid(row=1, column=0, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Clear Canvas", bg="#64748B", activebackground="#475569",
                  command=self.clear_fields, **btn_style).grid(row=1, column=1, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Close Window", bg="#0F172A", activebackground="#1E293B", command=self.exit_app,
                  **btn_style).grid(row=2, column=0, columnspan=2, padx=4, pady=(8, 2), sticky="nsew", ipady=6)

        # ================= Right Live Data Table Frame =================
        right_frame = tk.Frame(main_container, bg="white", bd=0, highlightbackground="#E2E8F0", highlightthickness=1)
        right_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        table_title = tk.Label(right_frame, text="Active Lodging and Accommodation Database Registry",
                               font=("Segoe UI", 12, "bold"), bg="#0F172A", fg="white", anchor="w", padx=15, pady=8)
        table_title.pack(fill=tk.X)

        # Scrollbar Config
        scrollx = ttk.Scrollbar(right_frame, orient=tk.HORIZONTAL)
        scrolly = ttk.Scrollbar(right_frame, orient=tk.VERTICAL)

        self.hotel_table = ttk.Treeview(
            right_frame,
            columns=("HotelID", "UserID", "HotelName", "Address", "Rating", "PricePerDay", "Contact"),
            xscrollcommand=scrollx.set,
            yscrollcommand=scrolly.set
        )

        scrollx.pack(side=tk.BOTTOM, fill=tk.X)
        scrolly.pack(side=tk.RIGHT, fill=tk.Y)

        scrollx.config(command=self.hotel_table.xview)
        scrolly.config(command=self.hotel_table.yview)

        self.hotel_table.heading("HotelID", text="Hotel ID")
        self.hotel_table.heading("UserID", text="User ID")
        self.hotel_table.heading("HotelName", text="Establishment Name")
        self.hotel_table.heading("Address", text="Street Address")
        self.hotel_table.heading("Rating", text="Stars")
        self.hotel_table.heading("PricePerDay", text="Rate/Day")
        self.hotel_table.heading("Contact", text="Contact Link")

        self.hotel_table["show"] = "headings"

        self.hotel_table.column("HotelID", width=80, anchor="center")
        self.hotel_table.column("UserID", width=80, anchor="center")
        self.hotel_table.column("HotelName", width=140, anchor="w")
        self.hotel_table.column("Address", width=160, anchor="w")
        self.hotel_table.column("Rating", width=65, anchor="center")
        self.hotel_table.column("PricePerDay", width=95, anchor="center")
        self.hotel_table.column("Contact", width=110, anchor="center")

        self.hotel_table.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Fetch active lines
        self.fetch_data()
        self.hotel_table.bind("<ButtonRelease-1>", self.get_cursor)

    # ================= CRUD Controller Logistics =================

    def validate_inputs(self):
        if not self.hotelid.get().strip():
            messagebox.showwarning("Validation Error", "Hotel ID tracking reference key is a mandatory entity.")
            return False
        return True

    def add_hotel(self):
        if not self.validate_inputs():
            return
        try:
            conn = get_connection()
            cursor = conn.cursor()
            query = """INSERT INTO Hotels (HotelID, UserID, HotelName, Address, Rating, PricePerDay, Contact)
                       VALUES (%s, %s, %s, %s, %s, %s, %s)"""
            values = (self.hotelid.get(), self.userid.get(), self.hotelname.get(), self.address.get(),
                      self.rating.get(), self.price.get(), self.contact.get())

            cursor.execute(query, values)
            conn.commit()
            cursor.close()
            conn.close()

            messagebox.showinfo("Success", "Hotel Entry Registered Successfully")
            self.fetch_data()
            self.clear_fields()
        except Exception as e:
            messagebox.showerror("Database Transaction Error", f"An anomaly occurred: {str(e)}")

    def update_hotel(self):
        if not self.validate_inputs():
            return
        try:
            conn = get_connection()
            cursor = conn.cursor()
            query = """UPDATE Hotels \
                       SET UserID=%s, \
                           HotelName=%s, \
                           Address=%s, \
                           Rating=%s, \
                           PricePerDay=%s, \
                           Contact=%s
                       WHERE HotelID = %s"""
            values = (self.userid.get(), self.hotelname.get(), self.address.get(), self.rating.get(),
                      self.price.get(), self.contact.get(), self.hotelid.get())

            cursor.execute(query, values)
            conn.commit()
            cursor.close()
            conn.close()

            messagebox.showinfo("Success", "Hotel Property Logs Modified Successfully")
            self.fetch_data()
            self.clear_fields()
        except Exception as e:
            messagebox.showerror("Database Transaction Error", f"An anomaly occurred: {str(e)}")

    def delete_hotel(self):
        if not self.validate_inputs():
            return
        if messagebox.askyesno("Verify Deletion",
                               "Are you sure you want to drop this record from the grid row system?"):
            try:
                conn = get_connection()
                cursor = conn.cursor()
                query = "DELETE FROM Hotels WHERE HotelID = %s"

                cursor.execute(query, (self.hotelid.get(),))
                conn.commit()
                cursor.close()
                conn.close()

                messagebox.showinfo("Deleted", "Hotel Entry Erased Successfully")
                self.fetch_data()
                self.clear_fields()
            except Exception as e:
                messagebox.showerror("Database Transaction Error", f"An anomaly occurred: {str(e)}")

    def clear_fields(self):
        self.hotelid.set("")
        self.userid.set("")
        self.hotelname.set("")
        self.address.set("")
        self.rating.set("")
        self.price.set("")
        self.contact.set("")

    def fetch_data(self):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM Hotels")
            rows = cursor.fetchall()

            self.hotel_table.delete(*self.hotel_table.get_children())

            if rows:
                for row in rows:
                    self.hotel_table.insert("", tk.END, values=row)
            cursor.close()
            conn.close()
        except Exception as e:
            print(f"Data Connection Fetch Error: {e}")

    def get_cursor(self, event=""):
        cursor_row = self.hotel_table.focus()
        contents = self.hotel_table.item(cursor_row)
        row = contents["values"]

        if row:
            self.hotelid.set(row[0])
            self.userid.set(row[1])
            self.hotelname.set(row[2])
            self.address.set(row[3])
            self.rating.set(row[4])
            self.price.set(row[5])
            self.contact.set(row[6])

    def exit_app(self):
        if messagebox.askyesno("Exit Systems", "Are you sure you want to close this window?"):
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    obj = HotelsWindow(root)
    root.mainloop()