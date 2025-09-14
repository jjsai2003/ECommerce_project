import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ----------------- Database Setup -----------------
conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    product TEXT,
    address TEXT,
    mobile TEXT,
    pincode TEXT,
    place TEXT
)
""")
conn.commit()

# ----------------- Global Variables -----------------
root = tk.Tk()
root.title("E-Commerce App")
root.geometry("1000x700")
root.configure(bg="white")

current_user = None
cart = []
page_history = []

# ----------------- Navigation Helpers -----------------
def navigate(page_func, *args):
    page_history.append((page_func, args))
    page_func(*args)

def back_button():
    if len(page_history) > 1:
        page_history.pop()
        last_page, args = page_history[-1]
        last_page(*args)

def clear_frame():
    for widget in root.winfo_children():
        widget.destroy()

# ----------------- Top Left Back Button -----------------
def top_back():
    back_btn = tk.Button(root, text="← Back", font=("Arial", 12), bg="#f8d7da", fg="black", command=back_button)
    back_btn.place(x=10, y=10)

# ----------------- Pages -----------------
def login_page():
    clear_frame()
    page_history.append((login_page, ()))

    top_back()

    tk.Label(root, text="Login", font=("Arial", 24, "bold"), bg="white", fg="black").pack(pady=60)

    frame = tk.Frame(root, bg="white")
    frame.pack(pady=20)

    tk.Label(frame, text="Username:", font=("Arial", 14), bg="white", fg="black").grid(row=0, column=0, pady=10, padx=5)
    username_entry = tk.Entry(frame, font=("Arial", 14))
    username_entry.grid(row=0, column=1, pady=10, padx=5)

    tk.Label(frame, text="Password:", font=("Arial", 14), bg="white", fg="black").grid(row=1, column=0, pady=10, padx=5)
    password_entry = tk.Entry(frame, show="*", font=("Arial", 14))
    password_entry.grid(row=1, column=1, pady=10, padx=5)

    def do_login():
        global current_user
        u, p = username_entry.get(), password_entry.get()
        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (u, p))
        if cursor.fetchone():
            current_user = u
            navigate(start_page)
        else:
            messagebox.showerror("Error", "Invalid credentials")

    tk.Button(root, text="Login", font=("Arial", 14), bg="#cfe2ff", fg="black", command=do_login).pack(pady=10)
    tk.Button(root, text="Signup", font=("Arial", 14), bg="#f8d7da", fg="black", command=lambda: navigate(signup_page)).pack(pady=5)

def signup_page():
    clear_frame()
    page_history.append((signup_page, ()))

    top_back()

    tk.Label(root, text="Signup", font=("Arial", 24, "bold"), bg="white", fg="black").pack(pady=60)

    frame = tk.Frame(root, bg="white")
    frame.pack(pady=20)

    tk.Label(frame, text="Username:", font=("Arial", 14), bg="white", fg="black").grid(row=0, column=0, pady=10, padx=5)
    username_entry = tk.Entry(frame, font=("Arial", 14))
    username_entry.grid(row=0, column=1, pady=10, padx=5)

    tk.Label(frame, text="Password:", font=("Arial", 14), bg="white", fg="black").grid(row=1, column=0, pady=10, padx=5)
    password_entry = tk.Entry(frame, show="*", font=("Arial", 14))
    password_entry.grid(row=1, column=1, pady=10, padx=5)

    def do_signup():
        try:
            cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username_entry.get(), password_entry.get()))
            conn.commit()
            messagebox.showinfo("Success", "Account created, please login")
            back_button()
        except:
            messagebox.showerror("Error", "Username already exists")

    tk.Button(root, text="Signup", font=("Arial", 14), bg="#cfe2ff", fg="black", command=do_signup).pack(pady=10)

def start_page():
    clear_frame()
    page_history.append((start_page, ()))

    top_back()

    title = tk.Label(root, text="E-Commerce App", font=("Arial", 28, "bold"), bg="white", fg="black")
    title.pack(pady=50)

    start_btn = tk.Button(root, text="Start Shopping", font=("Arial", 16), bg="#d1e7dd", fg="black",
                          command=lambda: navigate(brands_page))
    start_btn.pack(pady=20)

# ----------------- Top Menu -----------------
def top_menu():
    frame = tk.Frame(root, bg="white")
    frame.pack(anchor="ne", pady=10, padx=20)

    tk.Button(frame, text="Home", bg="#e2e3e5", fg="black", font=("Arial", 12),
              command=lambda: navigate(brands_page)).pack(side="left", padx=5)
    tk.Button(frame, text="Cart", bg="#d1e7dd", fg="black", font=("Arial", 12),
              command=lambda: navigate(cart_page)).pack(side="left", padx=5)
    tk.Button(frame, text="Orders", bg="#cfe2ff", fg="black", font=("Arial", 12),
              command=lambda: navigate(orders_page)).pack(side="left", padx=5)
    tk.Button(frame, text="Logout", bg="#f8d7da", fg="black", font=("Arial", 12),
              command=login_page).pack(side="left", padx=5)

# ----------------- Brands & Models -----------------
def brands_page():
    clear_frame()
    page_history.append((brands_page, ()))
    top_menu()

    tk.Label(root, text="Select a Laptop Brand", font=("Arial", 24, "bold"), bg="white", fg="black").pack(pady=20)

    brands = ["HP", "Dell", "Lenovo"]
    frame = tk.Frame(root, bg="white")
    frame.pack(pady=20)

    for i, brand in enumerate(brands):
        tk.Button(frame, text=brand, font=("Arial", 16), bg="#e2e3e5", fg="black",
                  command=lambda b=brand: navigate(models_page, b)).grid(row=0, column=i, padx=20, pady=10)

def models_page(brand):
    clear_frame()
    page_history.append((models_page, (brand,)))
    top_menu()
    top_back()

    tk.Label(root, text=f"{brand} Models", font=("Arial", 22, "bold"), bg="white", fg="black").pack(pady=20)

    models = {
        "HP": [("HP Pavilion 15", "₹55,000, i5, 8GB RAM, 512GB SSD"),
               ("HP Envy", "₹75,000, i7, 16GB RAM, 1TB SSD"),
               ("HP Spectre x360", "₹1,10,000, i7, 16GB RAM, 1TB SSD")],
        "Dell": [("Dell Inspiron", "₹60,000, i5, 8GB RAM, 512GB SSD"),
                 ("Dell XPS 13", "₹95,000, i7, 16GB RAM, 1TB SSD"),
                 ("Dell G5 15", "₹90,000, i7, 16GB RAM, 512GB SSD")],
        "Lenovo": [("Lenovo IdeaPad", "₹50,000, i5, 8GB RAM, 512GB SSD"),
                   ("Lenovo ThinkPad", "₹80,000, i7, 16GB RAM, 1TB SSD"),
                   ("Lenovo Legion 5", "₹85,000, i7, 16GB RAM, 512GB SSD")]
    }

    frame = tk.Frame(root, bg="white")
    frame.pack(pady=10)

    for i, (name, details) in enumerate(models[brand]):
        tk.Button(frame, text=f"{name}\n{details}", font=("Arial", 12), bg="#f8f9fa", fg="black", width=30, height=4,
                  command=lambda n=name, d=details: navigate(product_page, n, d)).grid(row=i//3, column=i%3, padx=15, pady=15)

def product_page(name, details):
    clear_frame()
    page_history.append((product_page, (name, details)))
    top_menu()
    top_back()

    tk.Label(root, text=name, font=("Arial", 22, "bold"), bg="white", fg="black").pack(pady=20)
    tk.Label(root, text=details, font=("Arial", 14), bg="white", fg="black").pack(pady=10)

    frame = tk.Frame(root, bg="white")
    frame.pack(pady=20)

    tk.Button(frame, text="Add to Cart", bg="#d1e7dd", fg="black", font=("Arial", 14),
              command=lambda: add_to_cart(name)).grid(row=0, column=0, padx=10)
    tk.Button(frame, text="Checkout", bg="#cfe2ff", fg="black", font=("Arial", 14),
              command=lambda: navigate(order_page, name)).grid(row=0, column=1, padx=10)

# ----------------- Cart & Orders Logic -----------------
def add_to_cart(item):
    cart.append(item)
    messagebox.showinfo("Cart", f"{item} added to cart!")

def remove_from_cart(item):
    cart.remove(item)
    messagebox.showinfo("Cart", f"{item} removed from cart!")
    navigate(cart_page)

def checkout_cart():
    if cart:
        navigate(order_page, cart[0])

def cancel_order(order_id):
    cursor.execute("DELETE FROM orders WHERE id=?", (order_id,))
    conn.commit()
    messagebox.showinfo("Cancelled", "Order cancelled")
    navigate(orders_page)

# ----------------- Cart Page -----------------
def cart_page():
    clear_frame()
    page_history.append((cart_page, ()))
    top_menu()
    top_back()

    tk.Label(root, text="Cart Items", font=("Arial", 22, "bold"), bg="white", fg="black").pack(pady=20)

    frame = tk.Frame(root, bg="white")
    frame.pack()

    for i, item in enumerate(cart):
        tk.Label(frame, text=item, font=("Arial", 14), bg="white", fg="black").grid(row=i, column=0, padx=10, pady=10)
        tk.Button(frame, text="Remove", bg="#f8d7da", fg="black", command=lambda it=item: remove_from_cart(it)).grid(row=i, column=1, padx=10)
        tk.Button(frame, text="Checkout", bg="#cfe2ff", fg="black", command=lambda it=item: navigate(order_page, it)).grid(row=i, column=2, padx=10)

# ----------------- Order Page -----------------
def order_page(product):
    clear_frame()
    page_history.append((order_page, (product,)))
    top_menu()
    top_back()

    tk.Label(root, text=f"Order: {product}", font=("Arial", 20, "bold"), bg="white", fg="black").pack(pady=20)

    frame = tk.Frame(root, bg="white")
    frame.pack(pady=20)

    tk.Label(frame, text="Name:", font=("Arial", 12), bg="white", fg="black").grid(row=0, column=0, pady=5)
    name_entry = tk.Entry(frame, font=("Arial", 12))
    name_entry.grid(row=0, column=1, pady=5)

    tk.Label(frame, text="Address:", font=("Arial", 12), bg="white", fg="black").grid(row=1, column=0, pady=5)
    addr_entry = tk.Entry(frame, font=("Arial", 12))
    addr_entry.grid(row=1, column=1, pady=5)

    tk.Label(frame, text="Mobile:", font=("Arial", 12), bg="white", fg="black").grid(row=2, column=0, pady=5)
    mob_entry = tk.Entry(frame, font=("Arial", 12))
    mob_entry.grid(row=2, column=1, pady=5)

    tk.Label(frame, text="Pincode:", font=("Arial", 12), bg="white", fg="black").grid(row=3, column=0, pady=5)
    pin_entry = tk.Entry(frame, font=("Arial", 12))
    pin_entry.grid(row=3, column=1, pady=5)

    tk.Label(frame, text="Place:", font=("Arial", 12), bg="white", fg="black").grid(row=4, column=0, pady=5)
    place_entry = tk.Entry(frame, font=("Arial", 12))
    place_entry.grid(row=4, column=1, pady=5)

    def place_order():
        cursor.execute("INSERT INTO orders (username, product, address, mobile, pincode, place) VALUES (?,?,?,?,?,?)",
                       (current_user, product, addr_entry.get(), mob_entry.get(), pin_entry.get(), place_entry.get()))
        conn.commit()
        messagebox.showinfo("Success", "Order placed successfully!")
        if product in cart:
            cart.remove(product)
        navigate(orders_page)

    tk.Button(root, text="Buy Now", bg="#cfe2ff", fg="black", font=("Arial", 14), command=place_order).pack(pady=20)

# ----------------- Orders Page -----------------
def orders_page():
    clear_frame()
    page_history.append((orders_page, ()))
    top_menu()
    top_back()

    tk.Label(root, text="My Orders", font=("Arial", 22, "bold"), bg="white", fg="black").pack(pady=20)

    cursor.execute("SELECT id, product FROM orders WHERE username=?", (current_user,))
    orders = cursor.fetchall()

    frame = tk.Frame(root, bg="white")
    frame.pack(pady=10)

    for i, (oid, product) in enumerate(orders):
        tk.Label(frame, text=product, font=("Arial", 14), bg="white", fg="black").grid(row=i, column=0, padx=10, pady=10)
        tk.Button(frame, text="Cancel Order", bg="#f8d7da", fg="black", font=("Arial", 12),
                  command=lambda o=oid: cancel_order(o)).grid(row=i, column=1, padx=10)

# ----------------- Run -----------------
login_page()  # Start with authentication page
root.mainloop()
