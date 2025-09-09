import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

# Отладочное сообщение — выводится в консоль при запуске
print("Проверка")

# Функция для обновления времени на экране каждую секунду
def update_timer():
    global timer_running  # Используем глобальную переменную для отслеживания состояния
    if timer_running:
        current_time = int(timer_label['text'])  # Получаем текущее значение таймера
        if current_time > 0:
            # Уменьшаем время на 1 секунду
            timer_label['text'] = str(current_time - 1)
            # Запланировать следующий вызов этой функции через 1000 мс (1 секунда)
            root.after(1000, update_timer)
        else:
            # Когда время закончилось — показываем уведомление
            messagebox.showinfo("Время вышло!", "Время для перерыва или перехода к следующей задаче.")
            timer_running = False  # Останавливаем таймер

# Функция для запуска таймера
def start_timer():
    global timer_running
    if not timer_running:  # Запускаем только если таймер не работает
        timer_running = True
        update_timer()  # Начинаем отсчёт

# Функция для сброса таймера
def reset_timer():
    global timer_running
    timer_running = False  # Останавливаем таймер
    timer_label['text'] = '1500'  # Возвращаем значение по умолчанию (25 минут)

# Функция для установки пользовательского времени
def set_custom_time():
    global timer_running
    timer_running = False  # Останавливаем таймер перед изменением времени
    custom_time = time_entry.get()  # Получаем текст из поля ввода

    # Проверяем, что введено корректное число
    if custom_time.isdigit():
        timer_label['text'] = custom_time  # Устанавливаем новое время
    else:
        # Если ввод некорректен — показываем ошибку
        messagebox.showerror("Ошибка", "Введите правильное числовое значение.")

# Создание основного окна приложения
root = tk.Tk()
root.title("Таймер для концентрации внимания")  # Заголовок окна
root.geometry("500x400")  # Размер окна: 500x400 пикселей
root.resizable(False, False)  # Запрещаем изменение размера окна

# Установка фонового изображения
# ⚠️ ВАЖНО: файл "background.png" должен быть в той же папке, иначе будет ошибка!
background_image = tk.PhotoImage(file="background.png")
background_label = tk.Label(root, image=background_image)
background_label.place(relwidth=1, relheight=1)  # Растягиваем изображение на всё окно

# Настройка стилей для кнопок и меток (через ttk.Style)
style = ttk.Style()
style.configure("TButton", font=("Arial", 14), padding=10)  # Кнопки: шрифт, отступы
style.configure("TLabel",
                font=("Arial", 40, "bold"),
                background="black",
                foreground="white")  # Таймер: крупный белый текст на чёрном фоне

# Глобальная переменная для отслеживания, запущен ли таймер
timer_running = False

# === Элементы графического интерфейса ===

# Метка для отображения времени (основной таймер)
timer_label = ttk.Label(root, text="1500", anchor="center", style="TLabel")
timer_label.pack(pady=20)  # Размещаем с отступом сверху и снизу

# Контейнер для кнопок "Старт" и "Сброс"
button_frame = ttk.Frame(root)
button_frame.pack(pady=10)

# Кнопка "Старт" — запускает таймер
start_button = ttk.Button(button_frame, text="Старт", command=start_timer, style="TButton")
start_button.grid(row=0, column=0, padx=5)  # Слева

# Кнопка "Сброс" — сбрасывает таймер на 1500 секунд
reset_button = ttk.Button(button_frame, text="Сброс", command=reset_timer, style="TButton")
reset_button.grid(row=0, column=1, padx=5)  # Справа

# Поле ввода для установки своего времени
time_entry = ttk.Entry(root, font=("Arial", 20), justify='center', width=10)
time_entry.pack(pady=10)  # Центрируем с отступом

# Кнопка "Установить время" — применяет введённое значение
set_time_button = ttk.Button(root, text="Установить время", command=set_custom_time, style="TButton")
set_time_button.pack(pady=10)

# Запуск основного цикла обработки событий
# Программа работает, пока окно не закрыто
root.mainloop()