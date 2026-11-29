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
        self.new_game()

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
        title_frame = tk.Frame(self.root, bg=BG_COLOR)
        title_frame.pack(fill=tk.X, padx=40, pady=(20, 10))

        tk.Label(title_frame, text="Угадайте слово", font=("Arial", 28, "bold"), bg=BG_COLOR, fg=TEXT_COLOR).pack(anchor="w")
        tk.Label(title_frame, text="Называйте по одной букве. У вас есть 6 попыток.", font=("Arial", 12), bg=BG_COLOR, fg=GREY_TEXT).pack(anchor="w")

        main_frame = tk.Frame(self.root, bg=BG_COLOR)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=10)

        left_panel = tk.Frame(main_frame, bg=PANEL_COLOR, bd=1, relief=tk.SOLID, highlightbackground="#E5E5EA", highlightthickness=1)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 20))

        self.canvas = tk.Canvas(left_panel, bg=PANEL_COLOR, highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        tk.Label(left_panel, text="Пунктир — будущие части рисунка при ошибках.", font=("Arial", 10), bg=PANEL_COLOR, fg=GREY_TEXT).pack(side=tk.BOTTOM, anchor="w", padx=20, pady=10)

        right_panel = tk.Frame(main_frame, bg=PANEL_COLOR, bd=1, relief=tk.SOLID, highlightbackground="#E5E5EA", highlightthickness=1)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        tk.Label(right_panel, text="ЗАГАДАННОЕ СЛОВО", font=("Arial", 10, "bold"), bg=PANEL_COLOR, fg=GREY_TEXT).pack(anchor="w", padx=40, pady=(30, 10))

        self.word_display_frame = tk.Frame(right_panel, bg=PANEL_COLOR)
        self.word_display_frame.pack(anchor="w", padx=40)

        self.hint_label = tk.Label(right_panel, text="", font=("Arial", 10), bg=PANEL_COLOR, fg=GREY_TEXT)
        self.hint_label.pack(anchor="w", padx=40, pady=(10, 30))

        self.attempts_frame = tk.Frame(right_panel, bg="#F2F2F7")
        self.attempts_frame.pack(fill=tk.X, padx=40, pady=10)
        self.attempts_label = tk.Label(self.attempts_frame, text="", font=("Arial", 16, "bold"), bg="#F2F2F7", fg=TEXT_COLOR)
        self.attempts_label.pack(anchor="w", padx=20, pady=15)

        tk.Label(right_panel, text="Введите букву", font=("Arial", 12), bg=PANEL_COLOR, fg=TEXT_COLOR).pack(anchor="w", padx=40, pady=(20, 5))

        input_frame = tk.Frame(right_panel, bg=PANEL_COLOR)
        input_frame.pack(anchor="w", padx=40)

        self.entry = tk.Entry(input_frame, font=("Arial", 24), width=3, justify="center", bd=0, highlightthickness=1, highlightbackground="#C7C7CC", highlightcolor="#000000")
        self.entry.pack(side=tk.LEFT, padx=(0, 20), ipady=5)

        self.btn_check = tk.Button(input_frame, text="Проверить букву", font=("Arial", 14, "bold"), bg="#1C1C1E", fg="white", bd=0, padx=30, pady=10, activebackground="#3A3A3C", activeforeground="white", command=self.check_letter)
        self.btn_check.pack(side=tk.LEFT)

        tk.Label(right_panel, text="Только одна русская буква, от А до Я", font=("Arial", 10), bg=PANEL_COLOR, fg=GREY_TEXT).pack(anchor="w", padx=40, pady=10)

        bottom_frame = tk.Frame(self.root, bg="#EAEAEA")
        bottom_frame.pack(fill=tk.X, padx=40, pady=(10, 30))

        tk.Label(bottom_frame, text="Использованные буквы: ", font=("Arial", 12), bg="#EAEAEA", fg=TEXT_COLOR).pack(side=tk.LEFT, padx=20, pady=15)
        self.used_label = tk.Label(bottom_frame, text="Вы ещё не называли буквы", font=("Arial", 12), bg="#EAEAEA", fg=GREY_TEXT)
        self.used_label.pack(side=tk.LEFT, padx=10)
        
    def draw_base(self) -> None:
        """Отрисовывает статичную основу виселицы."""
        self.canvas.delete("all")
        self.canvas.create_line(50, 350, 250, 350, width=3, fill=LINE_COLOR)
        self.canvas.create_line(100, 350, 100, 50, width=3, fill=LINE_COLOR)
        self.canvas.create_line(100, 50, 200, 50, width=3, fill=LINE_COLOR)
        self.canvas.create_line(200, 50, 200, 80, width=3, fill=LINE_COLOR)

    def draw_part(self, part_index: int, error_state: bool) -> None:
        """Отрисовывает часть тела человечка (цвет зависит от статуса ошибки)."""
        color = LINE_COLOR if error_state else DASH_COLOR
        dash = () if error_state else (5, 5)
        width = 3 if error_state else 2

        if part_index == 0:
            self.canvas.create_oval(180, 80, 220, 120, outline=color, width=width, dash=dash)
        elif part_index == 1:
            self.canvas.create_line(200, 120, 200, 220, fill=color, width=width, dash=dash)
        elif part_index == 2:
            self.canvas.create_line(200, 140, 160, 180, fill=color, width=width, dash=dash)
        elif part_index == 3:
            self.canvas.create_line(200, 140, 240, 180, fill=color, width=width, dash=dash)
        elif part_index == 4:
            self.canvas.create_line(200, 220, 160, 280, fill=color, width=width, dash=dash)
        elif part_index == 5:
            self.canvas.create_line(200, 220, 240, 280, fill=color, width=width, dash=dash)

    def render_hangman(self) -> None:
        """Обновляет состояние человечка на основе оставшихся попыток."""
        self.draw_base()
        current_error_index = 6 - self.attempts

        for i in range(6):
            if i < current_error_index:
                self.draw_part(i, error_state=True)
            else:
                self.draw_part(i, error_state=False)
                
    def update_ui(self) -> None:
        """Синхронизирует визуальные элементы с текущим состоянием игры."""
        for widget in self.word_display_frame.winfo_children():
            widget.destroy()

        for letter in self.word:
            char = letter if letter in self.guessed else ""
            bg = "#FFFFFF" if letter in self.guessed else "#F2F2F7"

            lbl = tk.Label(self.word_display_frame, text=char, font=("Arial", 20, "bold"),
                           bg=bg, fg=TEXT_COLOR, width=2, height=1, relief=tk.FLAT)
            lbl.pack(side=tk.LEFT, padx=5)

        self.hint_label.config(text=f"{len(self.word)} букв · существительное")
        self.attempts_label.config(text=f"Осталось попыток: {self.attempts}")

        if self.guessed:
            used_str = ", ".join(sorted(self.guessed))
            self.used_label.config(text=used_str, fg=TEXT_COLOR)
        else:
            self.used_label.config(text="Вы ещё не называли буквы", fg=GREY_TEXT)

        self.render_hangman()

    def check_letter(self) -> None:
        """Проверяет введенную букву, обрабатывает некорректный ввод и обновляет игру."""
        try:
            letter = self.entry.get().strip().upper()
            self.entry.delete(0, tk.END)

            if not letter:
                raise ValueError("Вы ничего не ввели.")
            if len(letter) != 1:
                raise ValueError("Введите только ОДНУ букву.")
            if not letter.isalpha() or not ("А" <= letter <= "Я" or letter == "Ё"):
                raise ValueError("Введите русскую букву, а не цифру или символ.")

            if letter in self.guessed:
                messagebox.showwarning("Внимание", f"Букву '{letter}' вы уже называли!")
                return

            self.guessed.add(letter)

            if letter in self.word:
                self.update_ui()
                self.check_win()
            else:
                self.attempts -= 1
                self.update_ui()
                if self.attempts == 0:
                    messagebox.showerror("Игра окончена", f"Вы проиграли! Загаданное слово: {self.word}")
                    self.new_game()

        except ValueError as e:
            messagebox.showerror("Ошибка ввода", str(e))
        except Exception as e:
            messagebox.showerror("Ошибка", f"Непредвиденная ошибка: {e}")

    def check_win(self) -> None:
        """Проверяет, угаданы ли все буквы в слове."""
        for letter in self.word:
            if letter not in self.guessed:
                return
        messagebox.showinfo("Победа", f"Поздравляем! Вы угадали слово: {self.word}")
        self.new_game()

    def new_game(self) -> None:
        """Сбрасывает параметры и начинает новый раунд. Безопасно загружает слова из файла (если он есть)."""
        try:
            if os.path.exists("words.txt"):
                with open("words.txt", "r", encoding="utf-8") as f:
                    file_words = [line.strip().upper() for line in f if line.strip()]
                    if file_words:
                        self.words = file_words
        except Exception:
            pass

        self.word = random.choice(self.words)
        self.guessed.clear()
        self.attempts = 6
        self.update_ui()

    def show_rules(self) -> None:
        """Отображает правила игры в диалоговом окне."""
        messagebox.showinfo("Правила", "Компьютер загадывает слово.\nВы вводите по одной русской букве.\nЗа каждую неверную букву появляется часть виселицы.\nУ вас 6 попыток!")

if __name__ == "__main__":
    root = tk.Tk()
    app = HangmanApp(root)
    root.mainloop()
