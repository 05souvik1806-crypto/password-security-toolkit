import tkinter as tk
from tkinter import ttk, messagebox
import string
import secrets

# ---------------- Password Strength Logic ----------------
def check_password_strength(password):
    if not password:
        return "—"

    checks = [
        len(password) >= 8,
        any(ch.isupper() for ch in password),
        any(ch.islower() for ch in password),
        any(ch.isdigit() for ch in password),
        any(not ch.isalnum() for ch in password),
    ]
    score = sum(checks)

    if len(password) < 8 or score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    return "Strong"


def analyze_password(password):
    """Return a readable, general analysis without storing the password."""
    if not password:
        return ["Enter a password to see its analysis."]

    details = [
        f"Length: {len(password)} characters",
        f"Uppercase letters: {'Yes' if any(c.isupper() for c in password) else 'No'}",
        f"Lowercase letters: {'Yes' if any(c.islower() for c in password) else 'No'}",
        f"Numbers: {'Yes' if any(c.isdigit() for c in password) else 'No'}",
        f"Special characters: {'Yes' if any(not c.isalnum() for c in password) else 'No'}",
    ]
    return details


def get_suggestions(password):
    if not password:
        return ["Enter a password first."]

    suggestions = []
    if len(password) < 12:
        suggestions.append("Use 12 or more characters when practical.")
    if not any(c.isupper() for c in password):
        suggestions.append("Add at least one uppercase letter.")
    if not any(c.islower() for c in password):
        suggestions.append("Add at least one lowercase letter.")
    if not any(c.isdigit() for c in password):
        suggestions.append("Include at least one number.")
    if not any(not c.isalnum() for c in password):
        suggestions.append("Include a symbol, such as !, #, or %.")
    if not suggestions:
        suggestions.append("Good mix of character types. Avoid reusing this password.")
    suggestions.append("Use a unique password for every account.")
    return suggestions


# ---------------- Password Generator ----------------
def generate_password(length):
    alphabet = string.ascii_letters + string.digits + string.punctuation
    return "".join(secrets.choice(alphabet) for _ in range(length))


# ---------------- GUI Actions ----------------
def update_strength_display(strength):
    strength_label.config(text=f"Password strength: {strength}")
    colors = {"Weak": "#fecaca", "Medium": "#fde68a", "Strong": "#bbf7d0", "—": "#dbeafe"}
    strength_label.config(bg=colors.get(strength, "#dbeafe"))


def check_strength():
    password = password_entry.get()
    if not password:
        messagebox.showwarning("Missing password", "Please enter a password first.")
        return
    update_strength_display(check_password_strength(password))


def analyze():
    password = password_entry.get()
    if not password:
        messagebox.showwarning("Missing password", "Please enter a password first.")
        return

    analysis_text.config(state="normal")
    analysis_text.delete("1.0", tk.END)
    analysis_text.insert(tk.END, "\n".join("• " + item for item in analyze_password(password)))
    analysis_text.config(state="disabled")

    suggestions_text.config(state="normal")
    suggestions_text.delete("1.0", tk.END)
    suggestions_text.insert(tk.END, "\n".join("• " + item for item in get_suggestions(password)))
    suggestions_text.config(state="disabled")

    update_strength_display(check_password_strength(password))


def generate():
    try:
        length = int(length_entry.get())
    except ValueError:
        messagebox.showerror("Invalid length", "Please enter a whole number for password length.")
        return

    if not 8 <= length <= 64:
        messagebox.showerror("Invalid length", "Choose a password length from 8 to 64.")
        return

    result = generate_password(length)
    password_entry.delete(0, tk.END)
    password_entry.insert(0, result)
    generated_note.config(text="A password was generated and placed in the password field.")
    update_strength_display(check_password_strength(result))


def clear_fields():
    password_entry.delete(0, tk.END)
    length_entry.delete(0, tk.END)
    length_entry.insert(0, "16")
    generated_note.config(text="")
    analysis_text.config(state="normal")
    analysis_text.delete("1.0", tk.END)
    analysis_text.config(state="disabled")
    suggestions_text.config(state="normal")
    suggestions_text.delete("1.0", tk.END)
    suggestions_text.config(state="disabled")
    update_strength_display("—")


def toggle_password():
    password_entry.config(show="" if show_var.get() else "•")


# ---------------- Main Window ----------------
root = tk.Tk()
root.title("Password Toolkit")
root.geometry("900x790")
root.minsize(760, 680)
root.configure(bg="#dbeafe")

style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=9,
                background="#0f766e", foreground="white")
style.map("TButton", background=[("active", "#115e59")])
style.configure("TLabel", font=("Segoe UI", 10), background="#ffffff", foreground="#123047")
style.configure("Card.TFrame", background="#ffffff")
style.configure("CardTitle.TLabel", background="#ffffff", foreground="#075985",
                font=("Segoe UI", 13, "bold"))
style.configure("TCheckbutton", background="#ffffff", foreground="#123047")

# Blue page background with green accents
main = tk.Frame(root, bg="#dbeafe", padx=24, pady=20)
main.pack(fill="both", expand=True)

header = tk.Frame(main, bg="#1d4ed8", padx=20, pady=16)
header.pack(fill="x", pady=(0, 16))
tk.Label(header, text="PASSWORD TOOLKIT", bg="#1d4ed8", fg="white",
         font=("Segoe UI", 22, "bold")).pack(anchor="w")
tk.Label(header, text="Check strength • Analyze • Generate a stronger password",
         bg="#1d4ed8", fg="#dbeafe", font=("Segoe UI", 10)).pack(anchor="w", pady=(3, 0))

# Password input and actions
checker_card = ttk.Frame(main, style="Card.TFrame", padding=18)
checker_card.pack(fill="x", pady=(0, 12))
ttk.Label(checker_card, text="1. Password input", style="CardTitle.TLabel").pack(anchor="w")

password_row = tk.Frame(checker_card, bg="white")
password_row.pack(fill="x", pady=(10, 8))
password_entry = ttk.Entry(password_row, show="•", font=("Segoe UI", 12))
password_entry.pack(side="left", fill="x", expand=True, ipady=7, padx=(0, 10))
show_var = tk.BooleanVar(value=False)
ttk.Checkbutton(password_row, text="Show password", variable=show_var,
                command=toggle_password).pack(side="left")

actions = tk.Frame(checker_card, bg="white")
actions.pack(fill="x", pady=(3, 8))
ttk.Button(actions, text="Check Strength", command=check_strength).pack(side="left", padx=(0, 8))
ttk.Button(actions, text="Analyze Password", command=analyze).pack(side="left", padx=8)
ttk.Button(actions, text="Clear", command=clear_fields).pack(side="right")

strength_label = tk.Label(checker_card, text="Password strength: —",
                          bg="#dbeafe", fg="#123047", font=("Segoe UI", 11, "bold"),
                          padx=12, pady=9)
strength_label.pack(fill="x", pady=(6, 0))

# Password generator
generator_card = ttk.Frame(main, style="Card.TFrame", padding=18)
generator_card.pack(fill="x", pady=(0, 12))
ttk.Label(generator_card, text="2. Generate password", style="CardTitle.TLabel").pack(anchor="w")
length_row = tk.Frame(generator_card, bg="white")
length_row.pack(fill="x", pady=(10, 4))
ttk.Label(length_row, text="Password length:", background="white").pack(side="left")
length_entry = ttk.Entry(length_row, width=8, font=("Segoe UI", 10))
length_entry.pack(side="left", padx=10, ipady=4)
length_entry.insert(0, "16")
ttk.Button(length_row, text="Generate Password", command=generate).pack(side="left")
generated_note = tk.Label(generator_card, text="", bg="white", fg="#0f766e",
                          font=("Segoe UI", 9))
generated_note.pack(anchor="w", pady=(5, 0))

# Analysis and suggestions panels
lower = tk.Frame(main, bg="#dbeafe")
lower.pack(fill="both", expand=True)
lower.columnconfigure(0, weight=1)
lower.columnconfigure(1, weight=1)
lower.rowconfigure(0, weight=1)

analysis_card = ttk.Frame(lower, style="Card.TFrame", padding=14)
analysis_card.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
ttk.Label(analysis_card, text="3. Password analysis", style="CardTitle.TLabel").pack(anchor="w")
analysis_text = tk.Text(analysis_card, height=8, wrap="word", font=("Segoe UI", 10),
                        bg="#eff6ff", fg="#123047", relief="flat", padx=10, pady=10)
analysis_text.pack(fill="both", expand=True, pady=(8, 0))
analysis_text.config(state="disabled")

suggestions_card = ttk.Frame(lower, style="Card.TFrame", padding=14)
suggestions_card.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
ttk.Label(suggestions_card, text="4. Improvement suggestions", style="CardTitle.TLabel").pack(anchor="w")
suggestions_text = tk.Text(suggestions_card, height=8, wrap="word", font=("Segoe UI", 10),
                           bg="#ecfdf5", fg="#123047", relief="flat", padx=10, pady=10)
suggestions_text.pack(fill="both", expand=True, pady=(8, 0))
suggestions_text.config(state="disabled")

footer = tk.Label(main,
                  text="Privacy tip: this demo checks the password locally; do not share real account passwords.",
                  bg="#dbeafe", fg="#1e40af", font=("Segoe UI", 9))
footer.pack(anchor="w", pady=(10, 0))

root.mainloop()
