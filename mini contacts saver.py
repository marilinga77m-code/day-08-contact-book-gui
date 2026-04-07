import tkinter as tk
from tkinter import messagebox

contacts = []

def update_listbox():
    listbox.delete(0, tk.END)
    for contact in contacts:
        listbox.insert(tk.END, contact)

def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()

    if name == "" or phone == "":
        messagebox.showwarning("Warning", "Enter name and phone")
        return

    contacts.append(f"{name} - {phone}")
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    update_listbox()

def delete_contact():
    try:
        index = listbox.curselection()[0]
        contacts.pop(index)
        update_listbox()
    except:
        messagebox.showwarning("Warning", "Select a contact")

def search_contact():
    keyword = name_entry.get().lower()
    listbox.delete(0, tk.END)

    for contact in contacts:
        if keyword in contact.lower():
            listbox.insert(tk.END, contact)

# Window
root = tk.Tk()
root.title("Contact Book")
root.geometry("350x400")

# Inputs
tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Phone").pack()
phone_entry = tk.Entry(root)
phone_entry.pack()

# Buttons
tk.Button(root, text="Add Contact", command=add_contact).pack(pady=5)
tk.Button(root, text="Delete Contact", command=delete_contact).pack(pady=5)
tk.Button(root, text="Search", command=search_contact).pack(pady=5)
tk.Button(root, text="Show All", command=update_listbox).pack(pady=5)

# List
listbox = tk.Listbox(root, width=40, height=10)
listbox.pack(pady=10)

root.mainloop()
