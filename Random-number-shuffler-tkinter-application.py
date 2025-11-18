#!/usr/bin/env python3
"""
Небольшая утилита с GUI (Tkinter): выбирает текстовый файл с числами
в формате "1 2 3 4 ..." (или любыми пробел- и перевод-строка-разделителями),
случайно перемешивает все найденные числа и сохраняет результат
на рабочем столе в файл <original>_shuffled_<timestamp>.txt.

Простой и переносимый код, не требует внешних библиотек.
"""

import tkinter as tk
from tkinter import filedialog, messagebox
import os
import re
import random
import time

APP_TITLE = "Перемешать числа — сохранить на Рабочем столе"


def shuffle_numbers_in_file(input_path):
    # Считываем весь файл
    with open(input_path, 'r', encoding='utf-8') as f:
        text = f.read()
    # Ищем все целые числа (включая отрицательные при необходимости)
    nums = re.findall(r"-?\d+", text)
    if not nums:
        raise ValueError("В файле не найдено чисел в формате 1 2 3 ...")
    random.shuffle(nums)
    # Подготовим имя выходного файла
    desktop = os.path.join(os.path.expanduser('~'), 'Desktop')
    base = os.path.splitext(os.path.basename(input_path))[0]
    out_name = f"{base}_shuffled_{int(time.time())}.txt"
    out_path = os.path.join(desktop, out_name)
    # Запишем числа через пробел
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(' '.join(nums))
    return out_path, len(nums)


def on_choose_file():
    file_path = filedialog.askopenfilename(title="Выберите текстовый файл с числами",
                                           filetypes=[("Text files", "*.txt *.csv *.log *.dat"), ("All files", "*")])
    if not file_path:
        return
    try:
        out_path, count = shuffle_numbers_in_file(file_path)
    except Exception as e:
        messagebox.showerror("Ошибка", f"Не удалось обработать файл:\n{e}")
        return
    messagebox.showinfo("Готово", f"Файл с перемешанными числами сохранён:\n{out_path}\nВсего чисел: {count}")


def build_gui():
    root = tk.Tk()
    root.title(APP_TITLE)
    root.resizable(False, False)

    frm = tk.Frame(root, padx=20, pady=16)
    frm.pack()

    tk.Label(frm, text=("Выберите текстовый файл, содержащий числа через пробел или новые строки,\n"
                        "например: 1 2 3 4 5 ...\n\n"
                        "После выбора программа перемешает все числа и сохранит результат на рабочем столе."),
             justify=tk.LEFT).pack(pady=(0,12))

    btn = tk.Button(frm, text="Выбрать файл и перемешать числа", command=on_choose_file, width=36)
    btn.pack(pady=(0,8))

    quit_btn = tk.Button(frm, text="Выйти", command=root.quit, width=12)
    quit_btn.pack()

    root.mainloop()


if __name__ == '__main__':
    build_gui()
