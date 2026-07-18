import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import json
import os

# File to store offline SOS messages
MESSAGE_FILE = "offline_messages.json"


# Load saved messages
def load_messages():
    if os.path.exists(MESSAGE_FILE):
        with open(MESSAGE_FILE, "r") as file:
            return json.load(file)
    return []


# Save messages
def save_messages(messages):
    with open(MESSAGE_FILE, "w") as file:
        json.dump(messages, file, indent=4)


# Send SOS message
def send_sos():
    name = name_entry.get()
    location = location_entry.get()
    disaster = disaster_combo.get()
    message = message_entry.get("1.0", tk.END).strip()

    if name == "" or location == "" or message == "":
        messagebox.showwarning(
            "Missing Information",
            "Please enter Name, Location and Emergency Message."
        )
        return

    sos_data = {
        "name": name,
        "location": location,
        "disaster_type": disaster,
        "message": message,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": "Pending - Offline"
    }

    messages = load_messages()
    messages.append(sos_data)
    save_messages(messages)

    status_label.config(
        text="🚨 SOS SAVED SUCCESSFULLY!\nMessage will be relayed when network is available.",
        foreground="red"
    )

    messagebox.showinfo(
        "SOS Alert",
        "SOS message saved successfully!\n\n"
        "In the real system, this message can be relayed through nearby devices."
    )


# View pending messages
def view_messages():
    messages = load_messages()

    if not messages:
        messagebox.showinfo("Messages", "No pending SOS messages found.")
        return

    text = ""

    for i, msg in enumerate(messages, start=1):
        text += f"""
SOS #{i}
Name: {msg['name']}
Location: {msg['location']}
Disaster: {msg['disaster_type']}
Message: {msg['message']}
Time: {msg['time']}
Status: {msg['status']}
--------------------------------
"""

    messagebox.showinfo("Offline SOS Messages", text)


# Main Window
root = tk.Tk()
root.title("Disaster Communication Network")
root.geometry("600x650")
root.resizable(False, False)

# Title
title_label = tk.Label(
    root,
    text="🚨 DISASTER COMMUNICATION NETWORK",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=20)

subtitle_label = tk.Label(
    root,
    text="Offline Emergency Communication Prototype",
    font=("Arial", 11)
)
subtitle_label.pack(pady=5)

# Name
tk.Label(root, text="User Name:", font=("Arial", 11)).pack(pady=5)

name_entry = tk.Entry(root, width=50)
name_entry.pack()

# Location
tk.Label(root, text="Last Known Location:", font=("Arial", 11)).pack(pady=5)

location_entry = tk.Entry(root, width=50)
location_entry.pack()

# Disaster Type
tk.Label(root, text="Disaster Type:", font=("Arial", 11)).pack(pady=5)

disaster_combo = ttk.Combobox(
    root,
    values=[
        "Flood",
        "Cyclone",
        "Earthquake",
        "Landslide",
        "Other"
    ],
    state="readonly",
    width=47
)
disaster_combo.current(0)
disaster_combo.pack()

# Emergency Message
tk.Label(
    root,
    text="Emergency Message:",
    font=("Arial", 11)
).pack(pady=5)

message_entry = tk.Text(
    root,
    height=5,
    width=50
)
message_entry.pack()

# SOS Button
sos_button = tk.Button(
    root,
    text="🚨 SEND SOS",
    font=("Arial", 14, "bold"),
    width=25,
    height=2,
    command=send_sos
)
sos_button.pack(pady=20)

# View messages button
view_button = tk.Button(
    root,
    text="📡 VIEW OFFLINE SOS MESSAGES",
    font=("Arial", 11),
    command=view_messages
)
view_button.pack(pady=5)

# Status
status_label = tk.Label(
    root,
    text="System Ready",
    font=("Arial", 11)
)
status_label.pack(pady=20)

# Footer
footer_label = tk.Label(
    root,
    text="Disaster Communication Network | Python Prototype",
    font=("Arial", 9)
)
footer_label.pack(side="bottom", pady=10)


# Start application
root.mainloop()
