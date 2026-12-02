import tkinter as tk
from tkinter import ttk, messagebox
import pymysql
from config import MYSQL_PASSWORD

# 1. Database Connection Function
def connect_db():
    return pymysql.connect(
        host="localhost",
        user="root",
        password=MYSQL_PASSWORD,
        database="lost_found"
    )

# 2. Add a Lost or Found Item
def add_item():
    name = entry_name.get().strip()
    category = combo_category.get().strip()
    location = entry_location.get().strip()
    contact = entry_contact.get().strip()

    if not (name and category and location and contact):
        messagebox.showwarning("Missing Info", "Please fill in all fields!")
        return

    conn = connect_db()
    cur = conn.cursor()
    query = "INSERT INTO items (item_name, category, location, contact) VALUES (%s, %s, %s, %s)"
    cur.execute(query, (name, category, location, contact))
    conn.commit()
    conn.close()

    messagebox.showinfo("Success", f"{category} item '{name}' added!")
    clear_entries()
    view_items()

# 3. View / Search Items in Table
def view_items(search_term=""):
    for row in tree.get_children():
        tree.delete(row)

    conn = connect_db()
    cur = conn.cursor()

    if search_term:
        query = "SELECT * FROM items WHERE item_name LIKE %s OR location LIKE %s"
        like_pattern = f"%{search_term}%"
        cur.execute(query, (like_pattern, like_pattern))
    else:
        cur.execute("SELECT * FROM items")

    rows = cur.fetchall()
    conn.close()

    for row in rows:
        row_tag = "resolved" if row[5] == "Resolved" else "open"
        tree.insert("", tk.END, values=row, tags=(row_tag,))

def search_item():
    keyword = entry_search.get().strip()
    view_items(keyword)

# 4. Mark Selected Item as Resolved
def mark_resolved():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Select Item", "Click a row in the table first!")
        return

    item_values = tree.item(selected[0])["values"]
    item_id = item_values[0]
    current_status = item_values[5]

    if current_status == "Resolved":
        messagebox.showinfo("Already Resolved", f"Item ID {item_id} is already marked as Resolved.")
        return

    conn = connect_db()
    cur = conn.cursor()
    cur.execute("UPDATE items SET status='Resolved' WHERE item_id=%s", (item_id,))
    conn.commit()
    conn.close()

    messagebox.showinfo("Resolved", f"Item ID {item_id} marked as Resolved!")
    view_items()

# 5. Delete Selected Item from Table
def delete_item():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Select Item", "Click a row in the table first!")
        return

    item_values = tree.item(selected[0])["values"]
    item_id = item_values[0]
    item_name = item_values[1]

    confirm = messagebox.askyesno("Confirm Delete", f"Remove '{item_name}' (ID: {item_id}) permanently?")
    if not confirm:
        return

    conn = connect_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM items WHERE item_id=%s", (item_id,))
    conn.commit()
    conn.close()

    view_items()

def clear_entries():
    entry_name.delete(0, tk.END)
    combo_category.set("Lost")
    entry_location.delete(0, tk.END)
    entry_contact.delete(0, tk.END)

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Lost & Found Management System")
root.geometry("760x590")
root.configure(bg="#f1f5f9")

# Theme and Style Configuration
style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", font=("Segoe UI", 10), rowheight=28, background="white", fieldbackground="white")
style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"), background="#e2e8f0", foreground="#0f172a")
style.map("Treeview", background=[("selected", "#2563eb")])

# Top Header Banner
header = tk.Frame(root, bg="#1e293b", pady=14)
header.pack(fill="x")
tk.Label(header, text="Lost & Found Management System", font=("Segoe UI", 15, "bold"), bg="#1e293b", fg="white").pack()

# Card 1: Input Form
form_card = tk.Frame(root, bg="white", padx=20, pady=15, highlightbackground="#cbd5e1", highlightthickness=1)
form_card.pack(fill="x", padx=20, pady=(15, 10))

tk.Label(form_card, text="Item Name:", font=("Segoe UI", 10), bg="white").grid(row=0, column=0, sticky="w", pady=6)
entry_name = ttk.Entry(form_card, width=28, font=("Segoe UI", 10))
entry_name.grid(row=0, column=1, padx=(10, 25), pady=6)

tk.Label(form_card, text="Type:", font=("Segoe UI", 10), bg="white").grid(row=0, column=2, sticky="w", pady=6)
combo_category = ttk.Combobox(form_card, values=["Lost", "Found"], state="readonly", width=22, font=("Segoe UI", 10))
combo_category.set("Lost")
combo_category.grid(row=0, column=3, padx=(10, 0), pady=6)

tk.Label(form_card, text="Location:", font=("Segoe UI", 10), bg="white").grid(row=1, column=0, sticky="w", pady=6)
entry_location = ttk.Entry(form_card, width=28, font=("Segoe UI", 10))
entry_location.grid(row=1, column=1, padx=(10, 25), pady=6)

tk.Label(form_card, text="Contact:", font=("Segoe UI", 10), bg="white").grid(row=1, column=2, sticky="w", pady=6)
entry_contact = ttk.Entry(form_card, width=24, font=("Segoe UI", 10))
entry_contact.grid(row=1, column=3, padx=(10, 0), pady=6)

btn_submit = tk.Button(form_card, text="+ Submit Entry", font=("Segoe UI", 10, "bold"), bg="#16a34a", fg="white", relief="flat", padx=16, pady=5, cursor="hand2", command=add_item)
btn_submit.grid(row=2, column=0, columnspan=4, pady=(12, 2))

# Card 2: Search Bar & Records Table
table_card = tk.Frame(root, bg="white", padx=20, pady=15, highlightbackground="#cbd5e1", highlightthickness=1)
table_card.pack(fill="both", expand=True, padx=20, pady=(5, 15))

# Search Row
search_frame = tk.Frame(table_card, bg="white")
search_frame.pack(fill="x", pady=(0, 10))

tk.Label(search_frame, text="Search Item / Location:", font=("Segoe UI", 10), bg="white").pack(side="left")
entry_search = ttk.Entry(search_frame, width=30, font=("Segoe UI", 10))
entry_search.pack(side="left", padx=10)

tk.Button(search_frame, text="Search", font=("Segoe UI", 9, "bold"), bg="#334155", fg="white", relief="flat", padx=12, pady=3, cursor="hand2", command=search_item).pack(side="left")
tk.Button(search_frame, text="Show All", font=("Segoe UI", 9), bg="#e2e8f0", fg="#0f172a", relief="flat", padx=12, pady=3, cursor="hand2", command=lambda: view_items()).pack(side="left", padx=6)

# Structured Table (Treeview)
columns = ("ID", "Item Name", "Type", "Location", "Contact", "Status")
tree = ttk.Treeview(table_card, columns=columns, show="headings", height=6)

col_widths = {"ID": 45, "Item Name": 150, "Type": 75, "Location": 140, "Contact": 160, "Status": 85}
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=col_widths[col], anchor="center" if col in ["ID", "Type", "Status"] else "w")

# Color tags for row status
tree.tag_configure("resolved", background="#dcfce7", foreground="#166534")
tree.tag_configure("open", background="white", foreground="#0f172a")

# Pack bottom buttons FIRST so they never get pushed off-screen
action_frame = tk.Frame(table_card, bg="white")
action_frame.pack(side="bottom", fill="x", pady=(10, 0))

tk.Button(action_frame, text="Delete Selected", font=("Segoe UI", 9, "bold"), bg="#dc2626", fg="white", relief="flat", padx=14, pady=5, cursor="hand2", command=delete_item).pack(side="left")
tk.Button(action_frame, text="✓ Mark as Resolved", font=("Segoe UI", 10, "bold"), bg="#2563eb", fg="white", relief="flat", padx=15, pady=5, cursor="hand2", command=mark_resolved).pack(side="right")

# Pack table AFTER the buttons
tree.pack(fill="both", expand=True)

# Load existing items on startup
view_items()

root.mainloop()