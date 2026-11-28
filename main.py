import tkinter as tk
from tkinter import messagebox
import random
import os

# Цвета интерфейса 
BG_COLOR = "#F5F5F7"
PANEL_COLOR = "#FFFFFF"
TEXT_COLOR = "#1C1C1E"
GREY_TEXT = "#8E8E93"
LINE_COLOR = "#000000"
DASH_COLOR = "#C7C7CC"


class HangmanApp:
    """Главный класс приложения 'Виселица'. Управляет интерфейсом и игровой логикой."""

    def __init__(self, root: tk.Tk) -> None:
        """Инициализация окна, переменных и элементов интерфейса."""
        self.root = root
        self.root.title("Виселица")
        self.root.geometry("1000x650")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(True, True)

        self.words = ["ЛЕДОРУБ", "ПРОГРАММИРОВАНИЕ", "КОМПЬЮТЕР", "ТЕЛЕГРАММА", "ВИСЕЛИЦА", "ЛАБОРАТОРИЯ"]
        self.word = ""
        self.guessed = set()
        self.attempts = 6

        self.setup_ui()

    def setup_ui(self) -> None:
        """Создает меню, заголовки, панели и виджеты ввода."""
        menubar = tk.Menu(self.root)
        game_menu = tk.Menu(menubar, tearoff=0)
        game_menu.add_command(label="Новая игра", command=self.new_game)
        game_menu.add_command(label="Выход", command=self.root.quit)
        menubar.add_cascade(label="Игра", menu=game_menu)

        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="Правила", command=self.show_rules)
        menubar.add_cascade(label="Справка", menu=help_menu)
        self.root.config(menu=menubar)

if __name__ == "__main__":
    root = tk.Tk()
    app = HangmanApp(root)
    root.mainloop()
