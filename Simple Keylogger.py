import tkinter as tk
from datetime import datetime

LOG_FILE = "key_log.txt"

def key_pressed(event):
    key = event.keysym
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    log_entry = f"{timestamp} - {key}\n"
    print(log_entry.strip())

    with open(LOG_FILE, "a") as f:
        f.write(log_entry)

def close_app():
    root.destroy()

# Create window
root = tk.Tk()
root.title("Local Key Logger (Ethical Use Only)")
root.geometry("400x200")

label = tk.Label(
    root,
    text="Type inside this window.\nKeystrokes are logged locally.\nClose window to stop.",
    font=("Arial", 12),
    justify="center"
)
label.pack(expand=True)

# Bind key press event
root.bind("<KeyPress>", key_pressed)

# Bind Escape key to close
root.bind("<Escape>", lambda e: close_app())

# Handle close
root.protocol("WM_DELETE_WINDOW", close_app)

root.mainloop()