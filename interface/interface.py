import tkinter as tk
from datetime import datetime

BG = "#090b10"
GOLD = "#d4af37"
TEXT = "#ead5a0"

root = tk.Tk()
root.title("SmartHome Welcome")
root.attributes("-fullscreen", True)
root.configure(bg=BG)

frame = tk.Frame(
    root,
    bg=BG,
    highlightbackground=GOLD,
    highlightthickness=2
)

frame.pack(fill="both", expand=True, padx=25, pady=25)

crown = tk.Canvas(
    frame, width=160, height=110,
    bg=BG, highlightthickness=0
)

crown.pack(pady=(60, 10))

crown.create_polygon(
    20, 20, 50, 55, 80, 5,
    110, 55, 140, 20, 125, 85, 35, 85,
    fill=BG, outline=GOLD, width=3
)

crown.create_line(35, 95, 125, 95, fill=GOLD, width=3)

subtitle = tk.Label(
    frame, text="WELCOME HOME",
    font=("Georgia", 16), fg=GOLD, bg=BG
)
subtitle.pack(pady=10)

welcome = tk.Label(
    frame,
    text="HOŞ GELDİNİZ\nMAJESTELERİ",
    font=("Georgia", 55),
    fg=TEXT, bg=BG
)
welcome.pack(pady=30)

info = tk.Frame(frame, bg=BG)
info.pack(pady=30)

temperature = tk.Label(
    info, text="SICAKLIK\n-- °C",
    font=("Georgia", 25), fg=GOLD, bg=BG
)
temperature.grid(row=0, column=0, padx=50)

humidity = tk.Label(
    info, text="NEM\n% --",
    font=("Georgia", 25), fg=GOLD, bg=BG
)
humidity.grid(row=0, column=1, padx=50)

clock = tk.Label(
    info, font=("Georgia", 25),
    fg=GOLD, bg=BG
)
clock.grid(row=0, column=2, padx=50)

def update_clock():
    now = datetime.now().strftime("%H:%M:%S")
    clock.config(text=f"SAAT\n{now}")
    root.after(1000, update_clock)

update_clock()

root.bind("<Escape>", lambda event: root.destroy())
root.after(300000, root.destroy)

root.mainloop()