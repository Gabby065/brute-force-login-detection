
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# Track failed logins
failed_attempts = 0

# Save login activity
def save_log(message):
    with open("login_log.txt", "a") as file:
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{time} - {message}\n")

# Check username and password
def login():
    global failed_attempts

    username = username_entry.get()
    password = password_entry.get()

    if username == "admin" and password == "admin123":
        failed_attempts = 0
        save_log("Successful login")
        messagebox.showinfo("Success", "Login successful!")

    else:
        failed_attempts += 1
        save_log(f"Failed login for: {username}")

        if failed_attempts >= 3:
            save_log("Brute-force attack detected!")
            messagebox.showwarning(
                "Security Alert",
                "Too many failed attempts! Locked for 30 seconds."
            )
            login_button.config(state="disabled")
            root.after(30000, unlock)
        else:
            messagebox.showerror(
                "Login Failed",
                f"Incorrect login! Failed attempts: {failed_attempts}"
            )

# Unlock after 30 seconds
def unlock():
    global failed_attempts
    failed_attempts = 0
    login_button.config(state="normal")
    save_log("Login unlocked")
    messagebox.showinfo("Unlocked", "You can try again!")

# Create window
root = tk.Tk()
root.title("Brute-Force Login Detection System")
root.geometry("450x350")
root.configure(bg="#f0f0f0")

# Title
tk.Label(
    root,
    text="Secure Login System",
    font=("Arial", 18, "bold"),
    bg="#f0f0f0"
).pack(pady=25)

# Username
tk.Label(root, text="Username:", bg="#f0f0f0").pack()
username_entry = tk.Entry(root, width=30)
username_entry.pack(pady=5)

# Password
tk.Label(root, text="Password:", bg="#f0f0f0").pack()
password_entry = tk.Entry(root, width=30, show="*")
password_entry.pack(pady=5)

# Login button
login_button = tk.Button(
    root,
    text="Login",
    command=login,
    width=15,
    bg="#4CAF50",
    fg="white"
)
login_button.pack(pady=20)

# Start application
root.mainloop()
