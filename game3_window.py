import tkinter as tk
from tkinter import ttk, messagebox
import random

class RockPaperScissorsGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 Камень-Ножницы-Бумага")
        self.root.geometry("800x600")
        self.root.configure(bg='#2b2b2b')
        
        # Счетчики
        self.user_score = 0
        self.computer_score = 0
        
        # Режимы игры
        self.modes = {
            "level1": {
                "name": "Классический",
                "items": ["Камень", "Ножницы", "Бумага"],
                "rules": {
                    'Камень': ['Ножницы'],
                    'Ножницы': ['Бумага'],
                    'Бумага': ['Камень']
                }
            },
            "level2": {
                "name": "Расширенный",
                "items": ["Камень", "Ножницы", "Бумага", "Спок", "Ящерица"],
                "rules": {
                    'Камень': ['Ножницы', 'Ящерица'],
                    'Ножницы': ['Бумага', 'Ящерица'],
                    'Бумага': ['Камень', 'Спок'],
                    'Спок': ['Ножницы', 'Камень'],
                    'Ящерица': ['Бумага', 'Спок']
                }
            },
            "level3": {
                "name": "Креативный",
                "items": ["Мышка", "Кот", "Печенюшка", "Сервер", "Разработчик"],
                "rules": {
                    'Печенюшка': ['Сервер', 'Разработчик'],
                    'Мышка': ['Печенюшка', 'Сервер'],
                    'Кот': ['Печенюшка', 'Мышка'],
                    'Сервер': ['Разработчик', 'Кот'],
                    'Разработчик': ['Кот', 'Мышка']
                }
            }
        }
        
        self.current_mode = "level1"
        self.setup_ui()
    
    def setup_ui(self):
        # Заголовок
        title_frame = tk.Frame(self.root, bg='#2b2b2b')
        title_frame.pack(pady=20)
        
        tk.Label(
            title_frame,
            text="🎮 ИГРА: КАМЕНЬ-НОЖНИЦЫ-БУМАГА",
            font=("Arial", 24, "bold"),
            fg="#569cd6",
            bg='#2b2b2b'
        ).pack()
        
        tk.Label(
            title_frame,
            text="Выберите режим и предмет для игры!",
            font=("Arial", 12),
            fg="#d4d4d4",
            bg='#2b2b2b'
        ).pack()
        
        # Выбор режима
        mode_frame = tk.Frame(self.root, bg='#2b2b2b')
        mode_frame.pack(pady=10)
        
        tk.Label(
            mode_frame,
            text="Выберите режим игры:",
            font=("Arial", 12, "bold"),
            fg="white",
            bg='#2b2b2b'
        ).pack()
        
        mode_buttons_frame = tk.Frame(mode_frame, bg='#2b2b2b')
        mode_buttons_frame.pack(pady=5)
        
        for mode_key, mode_data in self.modes.items():
            btn = tk.Button(
                mode_buttons_frame,
                text=mode_data["name"],
                command=lambda m=mode_key: self.change_mode(m),
                bg="#0e639c" if mode_key == self.current_mode else "#3c3c3c",
                fg="white",
                font=("Arial", 10),
                width=15,
                height=2
            )
            btn.pack(side=tk.LEFT, padx=5)
        
        # Отображение доступных предметов
        items_frame = tk.Frame(self.root, bg='#2b2b2b')
        items_frame.pack(pady=20)
        
        tk.Label(
            items_frame,
            text="Доступные предметы:",
            font=("Arial", 12, "bold"),
            fg="white",
            bg='#2b2b2b'
        ).pack()
        
        self.items_label = tk.Label(
            items_frame,
            text=", ".join(self.modes[self.current_mode]["items"]),
            font=("Arial", 11),
            fg="#ce9178",
            bg='#2b2b2b'
        )
        self.items_label.pack()
        
        # Кнопки выбора предмета
        self.buttons_frame = tk.Frame(self.root, bg='#2b2b2b')
        self.buttons_frame.pack(pady=20)
        self.create_item_buttons()
        
        # Область вывода результатов
        result_frame = tk.Frame(self.root, bg='#1e1e1e', relief=tk.RAISED, borderwidth=2)
        result_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        self.result_text = tk.Text(
            result_frame,
            height=10,
            width=70,
            bg='#1e1e1e',
            fg='#d4d4d4',
            font=("Consolas", 10),
            wrap=tk.WORD,
            state=tk.DISABLED
        )
        
        scrollbar = tk.Scrollbar(result_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.result_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.result_text.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.result_text.yview)
        
        # Счет
        score_frame = tk.Frame(self.root, bg='#2b2b2b')
        score_frame.pack(pady=10)
        
        self.score_label = tk.Label(
            score_frame,
            text=f"Счет: ТЫ {self.user_score} - {self.computer_score} БОТ",
            font=("Arial", 14, "bold"),
            fg="white",
            bg='#2b2b2b'
        )
        self.score_label.pack()
        
        # Кнопки управления
        control_frame = tk.Frame(self.root, bg='#2b2b2b')
        control_frame.pack(pady=10)
        
        tk.Button(
            control_frame,
            text="🔄 Новая игра",
            command=self.new_game,
            bg="#388a34",
            fg="white",
            font=("Arial", 10),
            width=15,
            height=2
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            control_frame,
            text="📋 История игры",
            command=self.show_history,
            bg="#0e639c",
            fg="white",
            font=("Arial", 10),
            width=15,
            height=2
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            control_frame,
            text="❌ Выход",
            command=self.root.quit,
            bg="#d13438",
            fg="white",
            font=("Arial", 10),
            width=15,
            height=2
        ).pack(side=tk.LEFT, padx=5)
        
        # История ходов
        self.history = []
        
        # Приветствие
        self.add_to_result("🎮 Добро пожаловать в игру!\n")
        self.add_to_result(f"Выбран режим: {self.modes[self.current_mode]['name']}\n")
        self.add_to_result("Выберите предмет для начала игры!\n")
    
    def create_item_buttons(self):
        # Очищаем старые кнопки
        for widget in self.buttons_frame.winfo_children():
            widget.destroy()
        
        # Создаем новые кнопки для текущего режима
        items = self.modes[self.current_mode]["items"]
        for item in items:
            btn = tk.Button(
                self.buttons_frame,
                text=item,
                command=lambda i=item: self.play_round(i),
                bg="#3c3c3c",
                fg="white",
                font=("Arial", 11, "bold"),
                width=12,
                height=2,
                relief=tk.RAISED
            )
            btn.pack(side=tk.LEFT, padx=5, pady=5)
    
    def change_mode(self, mode_key):
        self.current_mode = mode_key
        self.items_label.config(text=", ".join(self.modes[mode_key]["items"]))
        self.create_item_buttons()
        
        # Обновляем кнопки режимов
        for frame in self.root.winfo_children():
            if isinstance(frame, tk.Frame):
                for widget in frame.winfo_children():
                    if isinstance(widget, tk.Button) and widget["text"] in [m["name"] for m in self.modes.values()]:
                        if widget["text"] == self.modes[mode_key]["name"]:
                            widget.config(bg="#0e639c")
                        else:
                            widget.config(bg="#3c3c3c")
        
        self.add_to_result(f"\n🔄 Режим изменен на: {self.modes[mode_key]['name']}\n")
    
    def play_round(self, user_choice):
        mode_data = self.modes[self.current_mode]
        computer_choice = random.choice(mode_data["items"])
        rules = mode_data["rules"]
        
        # Определяем победителя
        result_text = f"\n{'='*40}\n"
        result_text += f"Твой выбор: {user_choice}\n"
        result_text += f"Выбор бота: {computer_choice}\n"
        
        if user_choice == computer_choice:
            result_text += "🤝 НИЧЬЯ!\n"
        elif user_choice in rules[computer_choice]:
            result_text += "😢 БОТ ВЫИГРАЛ!\n"
            self.computer_score += 1
        else:
            result_text += "🎉 ТЫ ВЫИГРАЛ!\n"
            self.user_score += 1
        
        result_text += f"{'='*40}"
        
        self.add_to_result(result_text)
        self.update_score()
        
        # Сохраняем в историю
        self.history.append({
            "user": user_choice,
            "computer": computer_choice,
            "result": "Ничья" if user_choice == computer_choice else 
                     "Бот" if user_choice in rules[computer_choice] else "Ты"
        })
    
    def add_to_result(self, text):
        self.result_text.config(state=tk.NORMAL)
        self.result_text.insert(tk.END, text)
        self.result_text.see(tk.END)  # Автопрокрутка вниз
        self.result_text.config(state=tk.DISABLED)
    
    def update_score(self):
        self.score_label.config(
            text=f"Счет: ТЫ {self.user_score} - {self.computer_score} БОТ"
        )
    
    def new_game(self):
        self.user_score = 0
        self.computer_score = 0
        self.history = []
        self.update_score()
        
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)
        self.result_text.config(state=tk.DISABLED)
        
        self.add_to_result("🔄 Новая игра начата!\n")
        self.add_to_result(f"Режим: {self.modes[self.current_mode]['name']}\n")
    
    def show_history(self):
        if not self.history:
            messagebox.showinfo("История", "История игр пуста!")
            return
        
        history_window = tk.Toplevel(self.root)
        history_window.title("📋 История игр")
        history_window.geometry("500x400")
        history_window.configure(bg='#2b2b2b')
        
        tk.Label(
            history_window,
            text="📋 ИСТОРИЯ ПОСЛЕДНИХ ХОДОВ",
            font=("Arial", 14, "bold"),
            fg="#569cd6",
            bg='#2b2b2b'
        ).pack(pady=10)
        
        text_area = tk.Text(
            history_window,
            height=20,
            width=60,
            bg='#1e1e1e',
            fg='#d4d4d4',
            font=("Consolas", 9)
        )
        text_area.pack(padx=10, pady=10)
        
        for i, game in enumerate(self.history[-20:], 1):  # Последние 20 игр
            text_area.insert(tk.END, 
                f"Игра {i}:\n"
                f"  Ты: {game['user']}\n"
                f"  Бот: {game['computer']}\n"
                f"  Результат: {game['result']}\n"
                f"{'-'*30}\n"
            )

def main():
    root = tk.Tk()
    game = RockPaperScissorsGame(root)
    root.mainloop()

if __name__ == "__main__":
    main()