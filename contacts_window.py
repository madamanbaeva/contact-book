import subprocess
import tkinter as tk
from pathlib import Path
from tkinter import ttk

from config import MAX_CONTACTS
from models import Contact

DARK, GREEN, RED, BG, FONT = "#1f2937", "#16a34a", "#dc2626", "#f3f4f6", "Segoe UI"
FOLDER = Path(__file__).resolve().parent


def version():
    """Latest release tag taken from Git."""
    result = subprocess.run(["git", "describe", "--tags", "--abbrev=0"],
                            cwd=FOLDER, capture_output=True, text=True)
    return result.stdout.strip() or "dev"


class ContactApp:
    def __init__(self, root):
        self.contacts = []
        root.title(f"Байланыс кітапшасы {version()}")
        root.geometry("780x600")
        root.configure(bg=BG)

        head = tk.Frame(root, bg=DARK, padx=24, pady=14)
        head.pack(fill="x", padx=16, pady=16)
        tk.Label(head, text="Байланыс кітапшасы", bg=DARK, fg="white",
                 font=(FONT, 22, "bold")).pack(side="left")
        self.counter = tk.Label(head, bg=DARK, fg="#d1d5db", font=(FONT, 13))
        self.counter.pack(side="right")

        form = tk.Frame(root, bg=BG)
        form.pack(fill="x", padx=16)
        self.entries = []
        for column, title in enumerate(("Аты", "Телефон", "Email")):
            tk.Label(form, text=title, bg=BG, font=(FONT, 11)).grid(
                row=0, column=column, sticky="w")
            entry = tk.Entry(form, font=(FONT, 13), width=16)
            entry.grid(row=1, column=column, padx=(0, 8), ipady=3)
            self.entries.append(entry)
        tk.Button(form, text="Қосу", bg=GREEN, fg="white", relief="flat",
                  font=(FONT, 11, "bold"), padx=14,
                  command=self.add).grid(row=1, column=3)

        self.message = tk.Label(root, bg=BG, font=(FONT, 12, "bold"))
        self.message.pack(pady=8)

        bar = tk.Frame(root, bg=BG)
        bar.pack(fill="x", padx=16)
        tk.Label(bar, text="Іздеу:", bg=BG, font=(FONT, 11)).pack(side="left")
        self.query = tk.StringVar()
        self.query.trace_add("write", lambda *args: self.refresh())
        tk.Entry(bar, textvariable=self.query, font=(FONT, 12),
                 width=28).pack(side="left", padx=8)
        tk.Button(bar, text="Жою", bg=RED, fg="white", relief="flat",
                  font=(FONT, 10, "bold"), padx=12,
                  command=self.delete).pack(side="right")

        columns = ("name", "phone", "email")
        self.table = ttk.Treeview(root, columns=columns, show="headings")
        for column, title in zip(columns, ("Аты", "Телефон", "Email")):
            self.table.heading(column, text=title)
            self.table.column(column, width=220, anchor="center")
        self.table.pack(fill="both", expand=True, padx=16, pady=(8, 16))
        self.refresh()

    def show(self, text, color=RED):
        self.message.config(text=text, fg=color)

    def add(self):
        name, phone, email = (entry.get().strip() for entry in self.entries)
        if len(self.contacts) >= MAX_CONTACTS:
            return self.show("Кітапша толы")
        try:
            contact = Contact(name, phone, email)
        except ValueError:
            return self.show("Аты бос болмауы керек")
        if not contact.is_valid_phone():
            return self.show("Телефон 11 саннан тұруы керек")
        if "@" not in email:
            return self.show("Email дұрыс емес")
        self.contacts.append(contact)
        for entry in self.entries:
            entry.delete(0, "end")
        self.show(f"{name} қосылды", GREEN)
        self.refresh()

    def delete(self):
        selected = self.table.selection()
        if not selected:
            return self.show("Жою үшін контактіні таңдаңыз")
        for item in sorted(selected, key=int, reverse=True):
            del self.contacts[int(item)]
        self.show("Жойылды", GREEN)
        self.refresh()

    def refresh(self):
        self.table.delete(*self.table.get_children())
        query = self.query.get().lower()
        for index, c in enumerate(self.contacts):
            if query in c.name.lower() or query in c.phone:
                self.table.insert("", "end", iid=str(index),
                                  values=(c.name, c.phone, c.email))
        self.counter.config(text=f"{len(self.contacts)} / {MAX_CONTACTS}")


if __name__ == "__main__":
    root = tk.Tk()
    ContactApp(root)
    root.mainloop()
