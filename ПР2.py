import tkinter as tk

# Глобальные переменные
score = 0
record = 0
RECORD_FILE = "record.txt"

# Загрузка рекорда
try:
    with open(RECORD_FILE, "r") as f:
        record = int(f.read())
except:
    record = 0

def save_record():
    with open(RECORD_FILE, "w") as f:
        f.write(str(record))

def update_score():
    global score, record
    score += 1
    label_score.config(text=f"Очки: {score}")
    
    if score > record:
        record = score
        label_record.config(text=f"Рекорд: {record}")
        save_record()

def reset_score():
    global score
    score = 0
    label_score.config(text=f"Очки: {score}")

def key_event(event):
    if event.keysym in ["Return", "space"]:
        update_score()
    elif event.keysym == "r":
        reset_score()

# Создание окна
window = tk.Tk()
window.title("Кликер")
window.geometry("300x250")

# Элементы интерфейса
label_score = tk.Label(window, text=f"Очки: {score}", font=("Arial", 14))
label_score.pack(pady=10)

label_record = tk.Label(window, text=f"Рекорд: {record}", font=("Arial", 12), fg="blue")
label_record.pack(pady=5)

button = tk.Button(window, text="Кликни меня!", command=update_score, width=20, height=2)
button.pack(pady=20)

reset_btn = tk.Button(window, text="Сбросить счёт", command=reset_score)
reset_btn.pack(pady=5)

# Привязка событий
window.bind("<Key>", key_event)
window.protocol("WM_DELETE_WINDOW", lambda: (save_record(), window.destroy()))

window.mainloop()
