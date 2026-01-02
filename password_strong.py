import tkinter as tk
import re

def check_password():
    password = entry.get()

    strength = 0
    if len(password) >= 8:
        strength += 1
    if re.search(r"[A-Z]", password):
        strength += 1
    if re.search(r"[a-z]", password):
        strength += 1
    if re.search(r"[0-9]", password):
        strength += 1
    if re.search(r"[@$!%*?&]", password):
        strength += 1

    if strength <= 2:
        result_label.config(text="Zəif parol ❌", fg="red")
    elif strength == 3 or strength == 4:
        result_label.config(text="Orta parol ⚠️", fg="orange")
    else:
        result_label.config(text="Güclü parol ✅", fg="green")


# ---- GUI ----
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("350x200")
root.resizable(False, False)

tk.Label(root, text="Parol daxil et:", font=("Arial", 12)).pack(pady=10)

entry = tk.Entry(root, show="*", width=30)
entry.pack()

tk.Button(root, text="Yoxla", command=check_password).pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

root.mainloop()
