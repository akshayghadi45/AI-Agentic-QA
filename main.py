import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import db
import pdf_gen
from datetime import datetime
import os

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Stock Management & Bill Generation")
        self.root.geometry("800x600")

        self.notebook = ttk.Notebook(root)
        self.notebook.pack(expand=True, fill='both')

        self.admin_frame = ttk.Frame(self.notebook)
        self.bill_frame = ttk.Frame(self.notebook)

        self.notebook.add(self.admin_frame, text='Admin / Stock Management')
        self.notebook.add(self.bill_frame, text='Generate Bill')

        self.setup_admin_tab()
        self.setup_bill_tab()

    # --- Admin Tab Setup ---
    def setup_admin_tab(self):
        # Form to add a new product or update existing
        form_frame = ttk.LabelFrame(self.admin_frame, text="Add / Update Product")
        form_frame.pack(padx=10, pady=10, fill='x')

        ttk.Label(form_frame, text="Product Name:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.prod_name_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.prod_name_var).grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(form_frame, text="HSN Code:").grid(row=0, column=2, padx=5, pady=5, sticky='w')
        self.prod_hsn_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.prod_hsn_var).grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(form_frame, text="GST Rate (%):").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.prod_gst_var = tk.DoubleVar()
        ttk.Entry(form_frame, textvariable=self.prod_gst_var).grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(form_frame, text="Rate / Price:").grid(row=1, column=2, padx=5, pady=5, sticky='w')
        self.prod_price_var = tk.DoubleVar()
        ttk.Entry(form_frame, textvariable=self.prod_price_var).grid(row=1, column=3, padx=5, pady=5)

        ttk.Label(form_frame, text="Quantity:").grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.prod_qty_var = tk.IntVar()
        ttk.Entry(form_frame, textvariable=self.prod_qty_var).grid(row=2, column=1, padx=5, pady=5)

        ttk.Button(form_frame, text="Save / Update Product", command=self.save_product).grid(row=2, column=3, padx=5, pady=5)

        # Table showing stock
        list_frame = ttk.LabelFrame(self.admin_frame, text="Current Stock")
        list_frame.pack(padx=10, pady=10, expand=True, fill='both')

        columns = ('id', 'name', 'hsn', 'gst', 'price', 'quantity')
        self.stock_tree = ttk.Treeview(list_frame, columns=columns, show='headings')
        self.stock_tree.heading('id', text='ID')
        self.stock_tree.heading('name', text='Name')
        self.stock_tree.heading('hsn', text='HSN Code')
        self.stock_tree.heading('gst', text='GST Rate')
        self.stock_tree.heading('price', text='Price')
        self.stock_tree.heading('quantity', text='Quantity')

        self.stock_tree.column('id', width=30)
        self.stock_tree.column('name', width=200)
        self.stock_tree.column('hsn', width=80)
        self.stock_tree.column('gst', width=80)
        self.stock_tree.column('price', width=80)
        self.stock_tree.column('quantity', width=80)

        self.stock_tree.pack(expand=True, fill='both')
        self.stock_tree.bind('<Double-1>', self.on_stock_select)

        ttk.Button(list_frame, text="Delete Selected", command=self.delete_product).pack(pady=5)

        self.refresh_stock()

    def save_product(self):
        name = self.prod_name_var.get()
        hsn = self.prod_hsn_var.get()
        try:
            gst = float(self.prod_gst_var.get())
            price = float(self.prod_price_var.get())
            qty = int(self.prod_qty_var.get())
        except ValueError:
            messagebox.showerror("Error", "Invalid numeric fields")
            return

        if not name or not hsn:
            messagebox.showerror("Error", "Name and HSN are required")
            return

        existing = db.get_product_by_name(name)
        if existing:
            db.update_product(existing['id'], name, hsn, gst, price, qty)
            messagebox.showinfo("Success", f"Product '{name}' updated.")
        else:
            db.add_product(name, hsn, gst, price, qty)
            messagebox.showinfo("Success", f"Product '{name}' added.")

        self.refresh_stock()
        self.refresh_bill_products()

    def delete_product(self):
        selected = self.stock_tree.selection()
        if not selected:
            return
        item = self.stock_tree.item(selected[0])
        prod_id = item['values'][0]
        db.delete_product(prod_id)
        self.refresh_stock()
        self.refresh_bill_products()

    def refresh_stock(self):
        for item in self.stock_tree.get_children():
            self.stock_tree.delete(item)
        products = db.get_all_products()
        for p in products:
            self.stock_tree.insert('', 'end', values=(p['id'], p['name'], p['hsn_code'], p['gst_rate'], p['rate_price'], p['quantity']))

    def on_stock_select(self, event):
        selected = self.stock_tree.selection()
        if selected:
            item = self.stock_tree.item(selected[0])
            self.prod_name_var.set(item['values'][1])
            self.prod_hsn_var.set(item['values'][2])
            self.prod_gst_var.set(item['values'][3])
            self.prod_price_var.set(item['values'][4])
            self.prod_qty_var.set(item['values'][5])

    # --- Bill Tab Setup ---
    def setup_bill_tab(self):
        self.bill_items = []

        # Customer Details
        cust_frame = ttk.LabelFrame(self.bill_frame, text="Customer Details")
        cust_frame.pack(padx=10, pady=5, fill='x')

        ttk.Label(cust_frame, text="Client Name:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.client_name_var = tk.StringVar()
        ttk.Entry(cust_frame, textvariable=self.client_name_var).grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(cust_frame, text="Address:").grid(row=0, column=2, padx=5, pady=5, sticky='w')
        self.client_addr_var = tk.StringVar()
        ttk.Entry(cust_frame, textvariable=self.client_addr_var).grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(cust_frame, text="GST IN:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.client_gst_var = tk.StringVar()
        ttk.Entry(cust_frame, textvariable=self.client_gst_var).grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(cust_frame, text="Phone:").grid(row=1, column=2, padx=5, pady=5, sticky='w')
        self.client_phone_var = tk.StringVar()
        ttk.Entry(cust_frame, textvariable=self.client_phone_var).grid(row=1, column=3, padx=5, pady=5)

        # Invoice Details
        inv_frame = ttk.LabelFrame(self.bill_frame, text="Invoice Info")
        inv_frame.pack(padx=10, pady=5, fill='x')

        ttk.Label(inv_frame, text="Document No:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.doc_no_var = tk.StringVar(value=f"INV-{int(datetime.now().timestamp())}")
        ttk.Entry(inv_frame, textvariable=self.doc_no_var).grid(row=0, column=1, padx=5, pady=5)

        # Add Product to Bill
        add_frame = ttk.LabelFrame(self.bill_frame, text="Add Items")
        add_frame.pack(padx=10, pady=5, fill='x')

        ttk.Label(add_frame, text="Product:").grid(row=0, column=0, padx=5, pady=5)
        self.bill_product_cb = ttk.Combobox(add_frame, state="readonly")
        self.bill_product_cb.grid(row=0, column=1, padx=5, pady=5)
        self.refresh_bill_products()

        ttk.Label(add_frame, text="Quantity:").grid(row=0, column=2, padx=5, pady=5)
        self.bill_qty_var = tk.IntVar(value=1)
        ttk.Entry(add_frame, textvariable=self.bill_qty_var, width=5).grid(row=0, column=3, padx=5, pady=5)

        ttk.Button(add_frame, text="Add to Bill", command=self.add_to_bill).grid(row=0, column=4, padx=5, pady=5)

        # Bill Items Table
        items_frame = ttk.Frame(self.bill_frame)
        items_frame.pack(padx=10, pady=5, expand=True, fill='both')

        columns = ('name', 'qty', 'rate', 'total')
        self.bill_tree = ttk.Treeview(items_frame, columns=columns, show='headings')
        self.bill_tree.heading('name', text='Product')
        self.bill_tree.heading('qty', text='Quantity')
        self.bill_tree.heading('rate', text='Rate')
        self.bill_tree.heading('total', text='Total')
        self.bill_tree.pack(expand=True, fill='both')

        # Action Buttons
        btn_frame = ttk.Frame(self.bill_frame)
        btn_frame.pack(padx=10, pady=10)
        ttk.Button(btn_frame, text="Clear Bill", command=self.clear_bill).grid(row=0, column=0, padx=10)
        ttk.Button(btn_frame, text="Generate PDF", command=self.generate_bill_pdf).grid(row=0, column=1, padx=10)

    def refresh_bill_products(self):
        products = db.get_all_products()
        self.bill_product_names = [p['name'] for p in products]
        self.bill_product_cb['values'] = self.bill_product_names

    def add_to_bill(self):
        name = self.bill_product_cb.get()
        if not name:
            return
        try:
            qty = int(self.bill_qty_var.get())
        except ValueError:
            messagebox.showerror("Error", "Invalid quantity")
            return

        if qty <= 0:
            return

        product = db.get_product_by_name(name)
        if not product:
            return

        if product['quantity'] < qty:
            messagebox.showwarning("Warning", f"Not enough stock! Available: {product['quantity']}")
            return

        # Check if already in bill, add quantity
        for item in self.bill_items:
            if item['name'] == name:
                if product['quantity'] < item['quantity'] + qty:
                    messagebox.showwarning("Warning", f"Not enough stock! Available: {product['quantity']}")
                    return
                item['quantity'] += qty
                self.refresh_bill_tree()
                return

        # Add new item to bill
        bill_item = {
            'id': product['id'],
            'name': product['name'],
            'hsn_code': product['hsn_code'],
            'gst_rate': product['gst_rate'],
            'rate_price': product['rate_price'],
            'quantity': qty
        }
        self.bill_items.append(bill_item)
        self.refresh_bill_tree()

    def refresh_bill_tree(self):
        for item in self.bill_tree.get_children():
            self.bill_tree.delete(item)
        for item in self.bill_items:
            total = item['quantity'] * item['rate_price']
            self.bill_tree.insert('', 'end', values=(item['name'], item['quantity'], item['rate_price'], total))

    def clear_bill(self):
        self.bill_items = []
        self.refresh_bill_tree()

    def generate_bill_pdf(self):
        if not self.bill_items:
            messagebox.showwarning("Warning", "No items in bill")
            return

        filepath = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            filetypes=[("PDF files", "*.pdf")],
            initialfile=f"{self.doc_no_var.get()}.pdf"
        )
        if not filepath:
            return

        invoice_data = {
            'document_no': self.doc_no_var.get(),
            'date': datetime.now().strftime('%d.%m.%Y'),
            'client_name': self.client_name_var.get(),
            'client_address': self.client_addr_var.get(),
            'client_gst': self.client_gst_var.get(),
            'phone': self.client_phone_var.get()
        }

        try:
            pdf_gen.generate_invoice(filepath, invoice_data, self.bill_items)

            # Update stock in db
            for item in self.bill_items:
                db.update_quantity(item['id'], -item['quantity'])

            self.refresh_stock()
            messagebox.showinfo("Success", f"Invoice saved to {filepath}")
            self.clear_bill()
            self.doc_no_var.set(f"INV-{int(datetime.now().timestamp())}") # next invoice num
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate PDF: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
