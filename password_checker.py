import tkinter as tk
from tkinter import ttk
import string
import re

COMMON_PASSWORDS = {
    "password", "password123", "12345678", "123456789",
    "qwerty123", "admin123", "letmein", "welcome123",
    "iloveyou", "abc12345"
}

def analyze_password(password):
    """Return a strength label, score, and improvement suggestions."""
    checks = {
        "At least 8 characters": len(password) >= 8,
        "Uppercase letter (A-Z)": any(c.isupper() for c in password),
        "Lowercase letter (a-z)": any(c.islower() for c in password),
        "Number (0-9)": any(c.isdigit() for c in password),
        "Special symbol": any(c in string.punctuation for c in password),
    }
    score = sum(checks.values())
    suggestions = []

    if len(password) < 8:
        suggestions.append("Use at least 8 characters; 12 or more is better.")
    if not checks["Uppercase letter (A-Z)"]:
        suggestions.append("Add an uppercase letter.")
    if not checks["Lowercase letter (a-z)"]:
        suggestions.append("Add a lowercase letter.")
    if not checks["Number (0-9)"]:
        suggestions.append("Add a number.")
    if not checks["Special symbol"]:
        suggestions.append("Add a special symbol such as !, @, # or $.")
    if password.lower() in COMMON_PASSWORDS:
        suggestions.append("Avoid common passwords; choose a unique passphrase.")

    if len(password) < 8 or password.lower() in COMMON_PASSWORDS or score <= 2:
        strength = "WEAK"
    elif score <= 4:
        strength = "MEDIUM"
    else:
        strength = "STRONG"

    if not suggestions:
        suggestions.append("Good work. Use a unique password and never reuse it.")

    return strength, score, checks, suggestions


class PasswordCheckerApp:
    def __init__(self, root):
        self.root = root
        root.title("Password Strength Checker")
        root.geometry("620x610")
        root.minsize(560, 560)
        root.configure(bg="#f3f6fb")

        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TButton", font=("Segoe UI", 10), padding=8)

        header = tk.Frame(root, bg="#172554", pady=22)
        header.pack(fill="x")
        tk.Label(header, text="PASSWORD STRENGTH CHECKER",
                 font=("Segoe UI", 19, "bold"), fg="white",
                 bg="#172554").pack()
        tk.Label(header, text="A simple Cyber Security learning project",
                 font=("Segoe UI", 10), fg="#cbd5e1",
                 bg="#172554").pack(pady=(5, 0))

        body = tk.Frame(root, bg="#f3f6fb", padx=32, pady=22)
        body.pack(fill="both", expand=True)

        tk.Label(body, text="Enter a password to check",
                 font=("Segoe UI", 12, "bold"), bg="#f3f6fb",
                 fg="#172554").pack(anchor="w")

        entry_row = tk.Frame(body, bg="#f3f6fb")
        entry_row.pack(fill="x", pady=(10, 14))
        self.password_var = tk.StringVar()
        self.entry = ttk.Entry(entry_row, textvariable=self.password_var,
                               show="•", font=("Segoe UI", 12))
        self.entry.pack(side="left", fill="x", expand=True, ipady=7)
        self.visible = False
        self.show_button = ttk.Button(entry_row, text="Show",
                                       command=self.toggle_visibility)
        self.show_button.pack(side="left", padx=(8, 0))

        buttons = tk.Frame(body, bg="#f3f6fb")
        buttons.pack(fill="x")
        ttk.Button(buttons, text="Check Strength",
                   command=self.check).pack(side="left")
        ttk.Button(buttons, text="Clear",
                   command=self.clear).pack(side="left", padx=8)

        self.result = tk.Label(body, text="Strength: Not checked",
                               font=("Segoe UI", 16, "bold"),
                               bg="#f3f6fb", fg="#475569")
        self.result.pack(anchor="w", pady=(22, 8))

        self.progress = ttk.Progressbar(body, maximum=5, length=500,
                                        mode="determinate")
        self.progress.pack(fill="x", pady=(0, 18))

        tk.Label(body, text="Security checks",
                 font=("Segoe UI", 11, "bold"), bg="#f3f6fb",
                 fg="#172554").pack(anchor="w")
        self.check_labels = {}
        for label in [
            "At least 8 characters",
            "Uppercase letter (A-Z)",
            "Lowercase letter (a-z)",
            "Number (0-9)",
            "Special symbol",
        ]:
            row = tk.Frame(body, bg="#f3f6fb")
            row.pack(fill="x", pady=2)
            name = tk.Label(row, text=label, font=("Segoe UI", 10),
                            bg="#f3f6fb", fg="#334155")
            name.pack(side="left")
            status = tk.Label(row, text="Not checked",
                              font=("Segoe UI", 10, "bold"),
                              bg="#f3f6fb", fg="#64748b")
            status.pack(side="right")
            self.check_labels[label] = status

        tk.Label(body, text="Suggestions",
                 font=("Segoe UI", 11, "bold"), bg="#f3f6fb",
                 fg="#172554").pack(anchor="w", pady=(18, 5))
        self.suggestions = tk.Label(body, text="Your suggestions will appear here.",
                                    justify="left", anchor="w",
                                    wraplength=540, font=("Segoe UI", 10),
                                    bg="white", fg="#334155",
                                    padx=12, pady=10, relief="solid",
                                    bd=1)
        self.suggestions.pack(fill="x")

        tk.Label(root, text="Privacy note: password is checked locally and is not saved.",
                 font=("Segoe UI", 9), bg="#e2e8f0",
                 fg="#475569", pady=9).pack(fill="x", side="bottom")
        self.entry.focus_set()
        root.bind("<Return>", lambda event: self.check())

    def toggle_visibility(self):
        self.visible = not self.visible
        self.entry.configure(show="" if self.visible else "•")
        self.show_button.configure(text="Hide" if self.visible else "Show")

    def check(self):
        password = self.password_var.get()
        if not password:
            self.result.configure(text="Please enter a password",
                                  fg="#b45309")
            self.progress["value"] = 0
            self.suggestions.configure(text="Type a password in the field above.")
            for label in self.check_labels.values():
                label.configure(text="Not checked", fg="#64748b")
            return

        strength, score, checks, tips = analyze_password(password)
        colors = {"WEAK": "#dc2626", "MEDIUM": "#d97706", "STRONG": "#15803d"}
        self.result.configure(text=f"Strength: {strength}  ({score}/5)",
                              fg=colors[strength])
        self.progress["value"] = score

        for label, passed in checks.items():
            self.check_labels[label].configure(
                text="PASS" if passed else "MISSING",
                fg="#15803d" if passed else "#dc2626"
            )
        self.suggestions.configure(
            text="\n".join(f"• {tip}" for tip in tips)
        )

    def clear(self):
        self.password_var.set("")
        self.result.configure(text="Strength: Not checked", fg="#475569")
        self.progress["value"] = 0
        self.suggestions.configure(text="Your suggestions will appear here.")
        for label in self.check_labels.values():
            label.configure(text="Not checked", fg="#64748b")
        self.entry.focus_set()


if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordCheckerApp(root)
    root.mainloop()
