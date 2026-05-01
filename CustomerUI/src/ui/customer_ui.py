import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

from services.customer_service import CustomerService
from models.customer import Customer


class CustomerUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Customer Management System")
        self.root.geometry("1250x750")
        self.root.configure(bg="#f4f6f9")

        self.selected_customer_id = None

        # ---------------- STYLE ----------------
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("TLabel", font=("Segoe UI", 10))
        style.configure("TButton", font=("Segoe UI", 10))
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=28)
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))

        # ---------------- TITLE ----------------
        title = tk.Label(
            root,
            text="CUSTOMER MANAGEMENT SYSTEM",
            font=("Segoe UI", 16, "bold"),
            bg="#f4f6f9",
            fg="#2c3e50"
        )
        title.pack(pady=10)

        # ---------------- FORM FRAME ----------------
        form_frame = tk.LabelFrame(root, text="Customer Details", padx=15, pady=15, bg="white")
        form_frame.pack(fill="x", padx=15, pady=10)

        # Row 1
        self._label(form_frame, "First Name", 0, 0)
        self._label(form_frame, "Last Name", 0, 2)
        self._label(form_frame, "Email", 0, 4)

        self.first_name = self._entry(form_frame, 0, 1)
        self.last_name = self._entry(form_frame, 0, 3)
        self.email = self._entry(form_frame, 0, 5)

        # Row 2
        self._label(form_frame, "Phone", 1, 0)
        self._label(form_frame, "DOB", 1, 2)
        self._label(form_frame, "Gender", 1, 4)

        self.phone = self._entry(form_frame, 1, 1)
        self.dob = self._entry(form_frame, 1, 3)
        self.gender = ttk.Combobox(form_frame, values=["Male", "Female", "Other"], width=22)
        self.gender.grid(row=1, column=5, padx=5, pady=5)

        # Row 3
        self._label(form_frame, "Address 1", 2, 0)
        self._label(form_frame, "Address 2", 2, 2)
        self._label(form_frame, "City", 2, 4)

        self.address1 = self._entry(form_frame, 2, 1)
        self.address2 = self._entry(form_frame, 2, 3)
        self.city = self._entry(form_frame, 2, 5)

        # Row 4
        self._label(form_frame, "State", 3, 0)
        self._label(form_frame, "Postal", 3, 2)
        self._label(form_frame, "Country", 3, 4)

        self.state = self._entry(form_frame, 3, 1)
        self.postal = self._entry(form_frame, 3, 3)
        self.country = self._entry(form_frame, 3, 5)

        # ---------------- BUTTONS ----------------
        btn_frame = tk.Frame(root, bg="#f4f6f9")
        btn_frame.pack(pady=10)

        self._btn(btn_frame, "Add", "#2ecc71", self.add).pack(side="left", padx=5)
        self._btn(btn_frame, "Update", "#3498db", self.update).pack(side="left", padx=5)
        self._btn(btn_frame, "Delete", "#e74c3c", self.delete).pack(side="left", padx=5)
        self._btn(btn_frame, "Clear", "#7f8c8d", self.clear).pack(side="left", padx=5)

        # ---------------- TABLE ----------------
        table_frame = tk.Frame(root)
        table_frame.pack(fill="both", expand=True, padx=15, pady=10)

        self.tree = ttk.Treeview(
            table_frame,
            columns=("ID", "Name", "Email", "Phone", "City", "Country"),
            show="headings"
        )

        cols = ["ID", "Name", "Email", "Phone", "City", "Country"]
        widths = [60, 200, 220, 120, 150, 120]

        for c, w in zip(cols, widths):
            self.tree.heading(c, text=c)
            self.tree.column(c, width=w)

        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<ButtonRelease-1>", self.select_row)

        self.load()

    # ---------------- UI HELPERS ----------------
    def _label(self, parent, text, r, c):
        tk.Label(parent, text=text, bg="white").grid(row=r, column=c, padx=5, pady=5, sticky="w")

    def _entry(self, parent, r, c):
        e = tk.Entry(parent, width=25)
        e.grid(row=r, column=c, padx=5, pady=5)
        return e

    def _btn(self, parent, text, color, cmd):
        return tk.Button(
            parent,
            text=text,
            command=cmd,
            bg=color,
            fg="white",
            width=14,
            relief="flat",
            font=("Segoe UI", 10, "bold")
        )

    # ---------------- LOAD ----------------
    def load(self):
        for i in self.tree.get_children():
            self.tree.delete(i)

        customers = CustomerService.get_customers()

        for c in customers:
            self.tree.insert(
                "",
                "end",
                values=(
                    c.customer_id,
                    f"{c.first_name} {c.last_name or ''}",
                    c.email,
                    c.phone,
                    c.city,
                    c.country
                )
            )

    # ---------------- SELECT ----------------
    def select_row(self, event):
        selected = self.tree.focus()
        data = self.tree.item(selected, "values")

        if not data:
            return

        self.selected_customer_id = int(data[0])
        customer = CustomerService.get_customer(self.selected_customer_id)

        if customer:
            self.fill_form(customer)

    # ---------------- FILL FORM ----------------
    def fill_form(self, c):
        self.clear()

        self.first_name.insert(0, c.first_name or "")
        self.last_name.insert(0, c.last_name or "")
        self.email.insert(0, c.email or "")
        self.phone.insert(0, c.phone or "")
        self.dob.insert(0, str(c.date_of_birth)[:10] if c.date_of_birth else "")
        self.gender.set(c.gender or "")

        self.address1.insert(0, c.address_line1 or "")
        self.address2.insert(0, c.address_line2 or "")
        self.city.insert(0, c.city or "")
        self.state.insert(0, c.state or "")
        self.postal.insert(0, c.postal_code or "")
        self.country.insert(0, c.country or "")

    # ---------------- CRUD ----------------
    def add(self):
        customer = self.build_customer()
        CustomerService.create_customer(customer)
        messagebox.showinfo("Success", "Customer Added")
        self.load()
        self.clear()

    def update(self):
        if not self.selected_customer_id:
            messagebox.showwarning("Warning", "Select a customer first")
            return

        customer = self.build_customer()
        CustomerService.update_customer(self.selected_customer_id, customer)
        messagebox.showinfo("Success", "Customer Updated")
        self.load()

    def delete(self):
        if not self.selected_customer_id:
            messagebox.showwarning("Warning", "Select a customer first")
            return

        CustomerService.delete_customer(self.selected_customer_id)
        messagebox.showinfo("Success", "Customer Deleted")
        self.load()
        self.clear()

    # ---------------- BUILD ----------------
    def build_customer(self):
        dob_value = self.dob.get().strip()

        dob = None
        if dob_value:
            try:
                dob = datetime.strptime(dob_value, "%Y-%m-%d")
            except:
                messagebox.showerror("Error", "Invalid DOB format (YYYY-MM-DD)")

        return Customer(
            customer_id=0,
            first_name=self.first_name.get(),
            last_name=self.last_name.get(),
            email=self.email.get(),
            phone=self.phone.get(),
            date_of_birth=dob,
            gender=self.gender.get(),
            address_line1=self.address1.get(),
            address_line2=self.address2.get(),
            city=self.city.get(),
            state=self.state.get(),
            postal_code=self.postal.get(),
            country=self.country.get()
        )

    # ---------------- CLEAR ----------------
    def clear(self):
        self.selected_customer_id = None

        for e in [
            self.first_name, self.last_name, self.email, self.phone,
            self.dob, self.address1, self.address2,
            self.city, self.state, self.postal, self.country
        ]:
            e.delete(0, tk.END)

        self.gender.set("")