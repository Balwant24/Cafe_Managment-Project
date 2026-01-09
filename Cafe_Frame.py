# ==========================================
# Cafe Management System (GUI)
# Author: Balwant Ram
# Technology: Python + Tkinter
# Description: Clean & colored GUI cafe system
# ==========================================

import tkinter as tk
from tkinter import messagebox

# ------------------ COLORS ------------------
HEADER_BG = "#2C3E50"
MAIN_BG = "#ECF0F1"
BUTTON_BG = "#3498DB"
BUTTON_ACTIVE = "#2980B9"
TEXT_DARK = "#2C3E50"
SUCCESS_GREEN = "#27AE60"

# ------------------ MENU --------------------
MENU = {
    "Coffee": 40,
    "Tea": 20,
    "Sandwich": 60,
    "Burger": 80,
    "Pizza": 120
}

order = {}
total_amount = 0


# ------------------ FUNCTIONS ----------------
def add_item():
    """Add selected item and quantity to order"""
    global total_amount

    item = item_var.get()
    qty = qty_var.get()

    if item == "" or qty <= 0:
        messagebox.showwarning("Invalid Input", "Please select item and quantity")
        return

    cost = MENU[item] * qty
    total_amount += cost

    order[item] = order.get(item, 0) + qty

    order_list.insert(tk.END, f"{item} x {qty} = ₹{cost}")
    total_label.config(text=f"Total: ₹{total_amount}")

    qty_var.set(1)


def generate_bill():
    """Show final bill"""
    if not order:
        messagebox.showinfo("No Order", "No items added yet!")
        return

    bill = "------ FINAL BILL ------\n"
    for item, qty in order.items():
        bill += f"{item} x {qty} = ₹{MENU[item] * qty}\n"
    bill += f"\nTotal Amount: ₹{total_amount}"

    messagebox.showinfo("Bill", bill)


# ------------------ MAIN WINDOW ----------------
root = tk.Tk()
root.title("Cafe Management System")
root.geometry("420x540")
root.resizable(False, False)
root.configure(bg=MAIN_BG)

# ------------------ HEADER -------------------
header = tk.Frame(root, bg=HEADER_BG, height=70)
header.pack(fill="x")

tk.Label(
    header,
    text="☕ Python Cafe",
    bg=HEADER_BG,
    fg="white",
    font=("Poppins", 20, "bold")
).pack(pady=15)

# ------------------ CONTENT ------------------
content = tk.Frame(root, bg=MAIN_BG)
content.pack(fill="both", expand=True, pady=10)

# Item selection
tk.Label(
    content,
    text="Select Item",
    bg=MAIN_BG,
    fg=TEXT_DARK,
    font=("Arial", 11, "bold")
).pack()

item_var = tk.StringVar()
item_menu = tk.OptionMenu(content, item_var, *MENU.keys())
item_menu.config(width=15)
item_menu.pack(pady=5)

# Quantity
tk.Label(
    content,
    text="Quantity",
    bg=MAIN_BG,
    fg=TEXT_DARK,
    font=("Arial", 11, "bold")
).pack()

qty_var = tk.IntVar(value=1)
tk.Entry(content, textvariable=qty_var, width=5).pack(pady=5)

# Buttons
tk.Button(
    content,
    text="Add Item",
    bg=BUTTON_BG,
    fg="white",
    activebackground=BUTTON_ACTIVE,
    width=20,
    font=("Arial", 10, "bold"),
    command=add_item
).pack(pady=6)

tk.Button(
    content,
    text="Generate Bill",
    bg=SUCCESS_GREEN,
    fg="white",
    activebackground="#1E8449",
    width=20,
    font=("Arial", 10, "bold"),
    command=generate_bill
).pack(pady=6)

# Order list
tk.Label(
    content,
    text="Order Details",
    bg=MAIN_BG,
    fg=TEXT_DARK,
    font=("Arial", 11, "bold")
).pack(pady=8)

order_list = tk.Listbox(content, width=40, height=10)
order_list.pack()

# Total amount
total_label = tk.Label(
    content,
    text="Total: ₹0",
    bg=MAIN_BG,
    fg=TEXT_DARK,
    font=("Arial", 13, "bold")
)
total_label.pack(pady=12)

# ------------------ START APP -----------------
root.mainloop()
