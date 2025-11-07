import tkinter as tk

# Funktion für die mathematischen Operationen
def click(event):
    if event.widget["text"] == "=":
        try:
            result = eval(screen.get())
            screen.delete(0, tk.END)
            screen.insert(0, result)
        except Exception:
            screen.delete(0, tk.END)
            screen.insert(0, "Fehler")
    elif event.widget["text"] == "C":
        screen.delete(0, tk.END)
    else:
        screen.insert(tk.END, event.widget["text"])

root = tk.Tk()
root.title("Gelb-Schwarz-Weiß Rechner")
root.geometry("300x400")
root.configure(bg="yellow")

# Bildschirm (weiß)
screen = tk.Entry(root, font=("Arial", 20), bg="white", fg="black", borderwidth=4, relief="ridge", justify="right")
screen.pack(fill=tk.BOTH, ipadx=8, ipady=16, padx=10, pady=15)

# Tasten
button_frame = tk.Frame(root, bg="yellow")
button_frame.pack(fill=tk.BOTH, expand=True)

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", "C", "=", "+"],
]

for row in buttons:
    f = tk.Frame(button_frame, bg="yellow")
    f.pack(expand=True, fill=tk.BOTH)
    for char in row:
        b = tk.Button(f, text=char, font=("Arial", 18), bg="black", fg="yellow", borderwidth=0, relief="flat")
        b.pack(side=tk.LEFT, expand=True, fill=tk.BOTH, padx=2, pady=2)
        b.bind("<Button-1>", click)

root.mainloop()
