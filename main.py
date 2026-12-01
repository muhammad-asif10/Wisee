
import tkinter as tk
from tkinter import ttk
from wifi_monitor import get_wifi_info


# ==============================
# WINDOW CONFIGURATION
# ==============================

root = tk.Tk()
root.title("WiseeX")
root.geometry("800x400")
root.minsize(800, 450)
root.configure(bg="#101827")


# ==============================
# HEADER
# ==============================

title = tk.Label(
    root,
    text="WiFi Signal Monitor",
    font=("Segoe UI", 26, "bold"),
    bg="#101827",
    fg="white"
)
title.pack(pady=20)


# ==============================
# SIGNAL PERCENTAGE
# ==============================

signal_label = tk.Label(
    root,
    text="--%",
    font=("Segoe UI", 48, "bold"),
    bg="#101827",
    fg="#22c55e"
)
signal_label.pack()


# ==============================
# CONNECTED NETWORK
# ==============================

network_label = tk.Label(
    root,
    text="Connecting...",
    bg="#101827",
    fg="white",
    font=("Segoe UI", 11)
)
network_label.pack(pady=10)


# ==============================
# CONNECTION DETAILS
# ==============================

details_frame = tk.Frame(
    root,
    bg="#1e293b",
    padx=20,
    pady=20
)

details_frame.pack(
    fill="x",
    padx=20,
    pady=10
)

self_details = {}

metrics = [
    ("RSSI", "rssi"),
    ("Receive Rate", "receive"),
    ("Transmit Rate", "transmit"),
    ("Channel", "channel"),
    ("Band", "band"),
    ("Radio Type", "radio")
]

for index, (label, key) in enumerate(metrics):

    row = index // 3
    col = index % 3

    card = tk.Frame(
        details_frame,
        bg="#1e293b"
    )

    card.grid(
        row=row,
        column=col,
        padx=15,
        pady=12,
        sticky="w"
    )

    tk.Label(
        card,
        text=label,
        bg="#1e293b",
        fg="#94a3b8",
        font=("Segoe UI", 10)
    ).pack(anchor="w")

    value = tk.Label(
        card,
        text="--",
        bg="#1e293b",
        fg="white",
        font=("Segoe UI", 16, "bold")
    )

    value.pack(anchor="w")

    self_details[key] = value


# ==============================
# SIGNAL PROGRESS BAR
# ==============================

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "WiFi.Horizontal.TProgressbar",
    troughcolor="#334155",
    background="#22c55e",
    borderwidth=0
)

progress = ttk.Progressbar(
    root,
    length=400,
    maximum=100,
    style="WiFi.Horizontal.TProgressbar"
)

progress.pack(pady=15)


# ==============================
# LIVE SIGNAL MONITORING
# ==============================

def update_signal():

    data = get_wifi_info()

    if data:

        signal = data["signal"]

        signal_label.config(
            text=f"{signal}%"
        )

        network_label.config(
            text=f"Connected: {data['ssid']}"
        )

        progress["value"] = signal

        # Change signal color based on quality
        if signal >= 70:
            signal_label.config(fg="#22c55e")

        elif signal >= 40:
            signal_label.config(fg="#eab308")

        else:
            signal_label.config(fg="#ef4444")

        # Update connection details
        for key, widget in self_details.items():

            value = data.get(key, "N/A")

            if key == "rssi" and value != "N/A":
                value = f"{value} dBm"

            elif key in ("receive", "transmit") and value != "N/A":
                value = f"{value} Mbps"

            widget.config(text=value)

    else:

        signal_label.config(
            text="--%",
            fg="#ef4444"
        )

        network_label.config(
            text="Not connected"
        )

        for widget in self_details.values():
            widget.config(text="--")

        progress["value"] = 0

    root.after(1000, update_signal)


# ==============================
# START APPLICATION
# ==============================

update_signal()

root.mainloop()
