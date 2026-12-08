import tkinter as tk
from tkinter import ttk
import winsound

expression = ""
history = []

# Operator emoji mapping
emoji_ops = {
    "➕": "+",
    "➖": "-",
    "✖️": "*",
    "➗": "/",
    "✨": "=",
    "🧼": "C"
}

def play_click_sound():
    try:
        winsound.PlaySound("beep.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
    except:
        pass

def animate_button(btn):
    original_color = btn.cget("bg")
    btn.config(bg="#ffd6fa")
    btn.after(150, lambda: btn.config(bg=original_color))

def click(event):
    global expression
    play_click_sound()
    text = event.widget.cget("text")
    animate_button(event.widget)

    mapped = emoji_ops.get(text, text)

    if mapped == "=":
        try:
            result = str(eval(expression))
            history.append(f"{expression} = {result}")
            if len(history) > 8:
                history.pop(0)
            update_history()
            screen_var.set(result)
            expression = result
        except:
            screen_var.set("Error 😵")
            expression = ""
    elif mapped == "C":
        expression = ""
        screen_var.set("")
    else:
        expression += mapped
        screen_var.set(expression)

def update_history():
    history_box.delete(1.0, tk.END)
    for entry in reversed(history):
        history_box.insert(tk.END, entry + "\n")

# Theme Configs
themes = {
    "Barbie": {"bg": "#ffe4f2", "btn": "#ff69b4", "fg": "#880e4f", "entry": "#fff0f5", "font": "Comic Sans MS"},
    "Pastel": {"bg": "#e0f7fa", "btn": "#b2ebf2", "fg": "#006064", "entry": "#f0ffff", "font": "Helvetica"},
    "Rainbow": {
        "bg": "#fffde7",
        "btn_colors": ["#FF1744", "#FF9100", "#FFEA00", "#00E676", "#00B0FF", "#D500F9"],
        "fg": "#4a148c",
        "entry": "#f3e5f5",
        "font": "Verdana"
    },
    "Dark": {"bg": "#212121", "btn": "#424242", "fg": "#fce4ec", "entry": "#263238", "font": "Courier New"},
}

def apply_theme(theme_name):
    theme = themes[theme_name]
    root.configure(bg=theme["bg"])
    header.config(bg=theme["bg"], fg=theme["fg"], font=(theme["font"], 16, "bold"))
    screen.config(bg=theme["entry"], fg=theme["fg"], font=(theme["font"], 18))
    history_box.config(bg=theme["entry"], fg=theme["fg"], font=(theme["font"], 10))
    history_label.config(bg=theme["bg"], fg=theme["fg"], font=(theme["font"], 12, "italic"))
    if "btn_colors" in theme:
        color_list = theme["btn_colors"]
        i = 0
        for row in btn_refs:
            for btn in row:
                btn.config(bg=color_list[i % len(color_list)], fg=theme["fg"], font=(theme["font"], 14))
                i += 1
    else:
        for row in btn_refs:
            for btn in row:
                btn.config(bg=theme["btn"], fg=theme["fg"], font=(theme["font"], 14))

# UI Setup
root = tk.Tk()
root.geometry("420x720")
root.title("💖 Pookie Sparkle Calculator")

screen_var = tk.StringVar()
screen = tk.Entry(root, textvar=screen_var, bd=0, relief="flat", justify='right')
screen.pack(fill="both", ipadx=8, pady=20, padx=20)

header = tk.Label(root, text="💖 Pookie Sparkle Calculator 💖")
header.pack()

theme_dropdown = ttk.Combobox(root, values=list(themes.keys()), state="readonly")
theme_dropdown.set("Barbie")
theme_dropdown.pack(pady=6)

def theme_changed(event):
    apply_theme(theme_dropdown.get())

theme_dropdown.bind("<<ComboboxSelected>>", theme_changed)

buttons = [
    ["7", "8", "9", "➗"],
    ["4", "5", "6", "✖️"],
    ["1", "2", "3", "➖"],
    ["0", "🧼", "✨", "➕"]
]

btn_refs = []

for row in buttons:
    frame = tk.Frame(root)
    frame.pack(pady=5)
    row_refs = []
    for btn in row:
        b = tk.Button(frame, text=btn, width=4, height=2, bd=0, relief="groove",
                      padx=12, pady=12)
        b.pack(side="left", padx=10)
        b.bind("<Button-1>", click)
        row_refs.append(b)
    btn_refs.append(row_refs)

history_label = tk.Label(root, text="📝 History")
history_label.pack()

history_box = tk.Text(root, height=6, width=45)
history_box.pack(pady=10)

# Apply initial theme
apply_theme("Barbie")

root.mainloop()
