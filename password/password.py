import tkinter as tk
from tkinter import messagebox
import random
import string
class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Generator")
        self.root.geometry("400x250")
        self.root.resizable(False, False)
        tk.Label(root, text="Password Length:", font=("Arial", 12)).pack(pady=5)
        self.length_entry = tk.Entry(root, font=("Arial", 12), width=10)
        self.length_entry.insert(0, "6") 
        self.length_entry.pack(pady=5)
        self.include_digits = tk.BooleanVar(value=True)
        self.include_special = tk.BooleanVar(value=True)
        tk.Checkbutton(root, text="Include Digits (0-9)", variable=self.include_digits, font=("Arial", 11)).pack()
        tk.Checkbutton(root, text="Include Special Characters (!@#$)", variable=self.include_special, font=("Arial", 11)).pack()
        tk.Button(root, text="Generate Password", font=("Arial", 12, "bold"),
                  command=self.generate_password).pack(pady=10)
        self.result_entry = tk.Entry(root, font=("Arial", 14), width=25, justify="center")
        self.result_entry.pack(pady=5)
        tk.Button(root, text="Copy", font=("Arial", 12), command=self.copy_password).pack(pady=5)
    def generate_password(self):
        try:
            length = int(self.length_entry.get())
            if length < 6:
                messagebox.showwarning("Warning", "Password length too short! Minimum is 6.")
                return
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number for length.")
            return
        characters = string.ascii_letters
        if self.include_digits.get():
            characters += string.digits
        if self.include_special.get():
            characters += string.punctuation
        if not characters:
            messagebox.showerror("Error", "No character sets selected.")
            return
        password = []
        password.append(random.choice(string.ascii_lowercase))
        password.append(random.choice(string.ascii_uppercase))
        if self.include_digits.get():
            password.append(random.choice(string.digits))
        if self.include_special.get():
            password.append(random.choice(string.punctuation))
        while len(password) < length:
            password.append(random.choice(characters))
        random.shuffle(password)
        generated = "".join(password)
        self.result_entry.delete(0, tk.END)
        self.result_entry.insert(0, generated)
    def copy_password(self):
        password = self.result_entry.get()
        if password:
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            messagebox.showinfo("Copied", "Password copied to clipboard!")
if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()
