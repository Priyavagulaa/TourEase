import tkinter as tk
from tkinter import ttk, messagebox
# Ensure your local db.py file is in the same directory
from db import get_connection


class ReviewsWindow:

    def __init__(self, root):
        self.root = root
        self.root.title("TourEase - Review Management")

        # Professional fixed geometry layout to prevent layout distortion
        self.root.attributes("-fullscreen", True)
        self.root.resizable(True, True)
        self.root.configure(bg="#F8FAFC")  # Modern slate-tinted off-white background

        # ================= Modern Style Configurations =================
        self.style = ttk.Style()
        self.style.theme_use("clam")

        # Treeview Custom Visual Settings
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
        self.reviewid = tk.StringVar()
        self.userid = tk.StringVar()
        self.rating = tk.StringVar()

        # ================= Header Banner =================
        title_frame = tk.Frame(self.root, bg="#1E293B", height=70)
        title_frame.pack(fill=tk.X, side=tk.TOP)
        title_frame.pack_propagate(False)

        title = tk.Label(
            title_frame,
            text="REVIEW MANAGEMENT SYSTEM",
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
        # FIX: width=360 is correctly set inside the Frame creation
        left_frame = tk.Frame(main_container, bg="white", bd=0, highlightbackground="#E2E8F0", highlightthickness=1,
                              width=360)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 15))
        left_frame.pack_propagate(False)

        # Heading Banner inside Left Panel
        form_heading = tk.Label(
            left_frame,
            text="Manage Customer Reviews",
            font=("Segoe UI", 13, "bold"),
            bg="#38BDF8",
            fg="#0F172A",
            pady=8
        )
        form_heading.pack(fill=tk.X, side=tk.TOP, pady=(0, 15))

        # Inner Container for padding
        form_container = tk.Frame(left_frame, bg="white")
        form_container.pack(fill=tk.BOTH, expand=True, padx=20)

        # Form Controls
        lbl_font = ("Segoe UI", 10, "bold")

        tk.Label(form_container, text="Review ID", bg="white", fg="#475569", font=lbl_font, anchor="w").pack(fill=tk.X,
                                                                                                             pady=(4,
                                                                                                                   2))
        self.review_id_entry = tk.Entry(form_container, textvariable=self.reviewid, font=("Segoe UI", 11), bd=1,
                                        relief=tk.SOLID)
        self.review_id_entry.pack(fill=tk.X, ipady=4, pady=(0, 8))

        tk.Label(form_container, text="User ID", bg="white", fg="#475569", font=lbl_font, anchor="w").pack(fill=tk.X,
                                                                                                           pady=(4, 2))
        tk.Entry(form_container, textvariable=self.userid, font=("Segoe UI", 11), bd=1, relief=tk.SOLID).pack(fill=tk.X,
                                                                                                              ipady=4,
                                                                                                              pady=(0,
                                                                                                                    8))

        tk.Label(form_container, text="Rating (1-5)", bg="white", fg="#475569", font=lbl_font, anchor="w").pack(
            fill=tk.X, pady=(4, 2))
        tk.Entry(form_container, textvariable=self.rating, font=("Segoe UI", 11), bd=1, relief=tk.SOLID).pack(fill=tk.X,
                                                                                                              ipady=4,
                                                                                                              pady=(0,
                                                                                                                    8))

        tk.Label(form_container, text="Comment Description", bg="white", fg="#475569", font=lbl_font, anchor="w").pack(
            fill=tk.X, pady=(4, 2))

        # Styled text box for multi-line user comments
        self.comment_box = tk.Text(form_container, height=5, font=("Segoe UI", 10), bd=1, relief=tk.SOLID, wrap=tk.WORD)
        self.comment_box.pack(fill=tk.X, pady=(0, 8))

        # ================= Action Buttons Layout =================
        btn_container = tk.Frame(left_frame, bg="white", pady=15)
        btn_container.pack(fill=tk.X, side=tk.BOTTOM, padx=20)

        btn_container.columnconfigure(0, weight=1)
        btn_container.columnconfigure(1, weight=1)

        btn_style = {"font": ("Segoe UI", 10, "bold"), "fg": "white", "relief": tk.FLAT, "activeforeground": "white",
                     "cursor": "hand2"}

        tk.Button(btn_container, text="Add Review", bg="#10B981", activebackground="#059669", command=self.add_review,
                  **btn_style).grid(row=0, column=0, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Update", bg="#0EA5E9", activebackground="#0284C7", command=self.update_review,
                  **btn_style).grid(row=0, column=1, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Delete", bg="#EF4444", activebackground="#DC2626", command=self.delete_review,
                  **btn_style).grid(row=1, column=0, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Clear Fields", bg="#64748B", activebackground="#475569",
                  command=self.clear_fields, **btn_style).grid(row=1, column=1, padx=4, pady=4, sticky="nsew", ipady=6)
        tk.Button(btn_container, text="Close Application", bg="#0F172A", activebackground="#1E293B",
                  command=self.exit_app, **btn_style).grid(row=2, column=0, columnspan=2, padx=4, pady=(10, 4),
                                                           sticky="nsew", ipady=6)

        # ================= Right Live Data Table Frame =================
        right_frame = tk.Frame(main_container, bg="white", bd=0, highlightbackground="#E2E8F0", highlightthickness=1)
        right_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        table_title = tk.Label(right_frame, text="Database Live Feedback Log", font=("Segoe UI", 12, "bold"),
                               bg="#0F172A", fg="white", anchor="w", padx=15, pady=8)
        table_title.pack(fill=tk.X)

        # Dynamic Scrolling Setup
        scrollx = ttk.Scrollbar(right_frame, orient=tk.HORIZONTAL)
        scrolly = ttk.Scrollbar(right_frame, orient=tk.VERTICAL)

        self.review_table = ttk.Treeview(
            right_frame,
            columns=("ReviewID", "UserID", "Rating", "Comment"),
            xscrollcommand=scrollx.set,
            yscrollcommand=scrolly.set
        )

        scrollx.pack(side=tk.BOTTOM, fill=tk.X)
        scrolly.pack(side=tk.RIGHT, fill=tk.Y)

        scrollx.config(command=self.review_table.xview)
        scrolly.config(command=self.review_table.yview)

        self.review_table.heading("ReviewID", text="Review ID")
        self.review_table.heading("UserID", text="User ID")
        self.review_table.heading("Rating", text="Rating Index")
        self.review_table.heading("Comment", text="User Submission Text Comments")

        self.review_table["show"] = "headings"

        self.review_table.column("ReviewID", width=100, anchor="center")
        self.review_table.column("UserID", width=100, anchor="center")
        self.review_table.column("Rating", width=100, anchor="center")
        self.review_table.column("Comment", width=300, anchor="w")

        self.review_table.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Process initialization
        self.fetch_data()
        self.review_table.bind("<ButtonRelease-1>", self.get_cursor)

    # ================= CRUD Controller Logistics =================

    def validate_inputs(self):
        if not self.reviewid.get().strip():
            messagebox.showwarning("Validation Error", "Review ID is required.")
            return False
        return True

    def add_review(self):
        if not self.validate_inputs():
            return
        try:
            conn = get_connection()
            cursor = conn.cursor()
            query = "INSERT INTO Reviews (ReviewID, UserID, Rating, Comment) VALUES (%s, %s, %s, %s)"
            values = (self.reviewid.get(), self.userid.get(), self.rating.get(),
                      self.comment_box.get("1.0", tk.END).strip())

            cursor.execute(query, values)
            conn.commit()
            cursor.close()
            conn.close()

            messagebox.showinfo("Success", "Review Added Successfully")
            self.fetch_data()
            self.clear_fields()
        except Exception as e:
            messagebox.showerror("Database Error", f"An error occurred: {str(e)}")

    def update_review(self):
        if not self.validate_inputs():
            return
        try:
            conn = get_connection()
            cursor = conn.cursor()
            query = "UPDATE Reviews SET UserID=%s, Rating=%s, Comment=%s WHERE ReviewID = %s"
            values = (self.userid.get(), self.rating.get(), self.comment_box.get("1.0", tk.END).strip(),
                      self.reviewid.get())

            cursor.execute(query, values)
            conn.commit()
            cursor.close()
            conn.close()

            messagebox.showinfo("Success", "Review Updated Successfully")
            self.fetch_data()
            self.clear_fields()
        except Exception as e:
            messagebox.showerror("Database Error", f"An error occurred: {str(e)}")

    def delete_review(self):
        if not self.validate_inputs():
            return
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this record?"):
            try:
                conn = get_connection()
                cursor = conn.cursor()
                query = "DELETE FROM Reviews WHERE ReviewID = %s"

                cursor.execute(query, (self.reviewid.get(),))
                conn.commit()
                cursor.close()
                conn.close()

                messagebox.showinfo("Deleted", "Review Deleted Successfully")
                self.fetch_data()
                self.clear_fields()
            except Exception as e:
                messagebox.showerror("Database Error", f"An error occurred: {str(e)}")

    def clear_fields(self):
        self.reviewid.set("")
        self.userid.set("")
        self.rating.set("")
        self.comment_box.delete("1.0", tk.END)

    def fetch_data(self):
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM Reviews")
            rows = cursor.fetchall()

            self.review_table.delete(*self.review_table.get_children())

            if rows:
                for row in rows:
                    self.review_table.insert("", tk.END, values=row)

            cursor.close()
            conn.close()
        except Exception as e:
            print(f"Fetch Error: {e}")

    def get_cursor(self, event=""):
        cursor_row = self.review_table.focus()
        contents = self.review_table.item(cursor_row)
        row = contents["values"]

        if row:
            self.reviewid.set(row[0])
            self.userid.set(row[1])
            self.rating.set(row[2])

            self.comment_box.delete("1.0", tk.END)
            self.comment_box.insert(tk.END, row[3])

    def exit_app(self):
        if messagebox.askyesno("Exit Systems", "Are you sure you want to exit?"):
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    obj = ReviewsWindow(root)
    root.mainloop()