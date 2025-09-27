import tkinter as tk
from tkinter import ttk


class AnimalApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Любимое животное")
        self.root.geometry("400x250")

        self.create_widgets()

    def create_widgets(self):
        # Стиль
        style = ttk.Style()
        style.configure("TLabel", font=("Arial", 12))
        style.configure("TButton", font=("Arial", 12))

        # Основной фрейм
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Поле имени пользователя
        ttk.Label(main_frame, text="Имя пользователя:").grid(
            row=0, column=0, sticky=tk.W, pady=10)

        self.username_entry = ttk.Entry(main_frame, width=30, font=("Arial", 12))
        self.username_entry.grid(row=0, column=1, pady=10, padx=10)

        # Поле животного
        ttk.Label(main_frame, text="Любимое животное:").grid(
            row=1, column=0, sticky=tk.W, pady=10)

        self.animal_entry = ttk.Entry(main_frame, width=30, font=("Arial", 12))
        self.animal_entry.grid(row=1, column=1, pady=10, padx=10)

        # Кнопка
        self.submit_button = ttk.Button(main_frame, text="Показать сообщение",
                                        command=self.show_message)
        self.submit_button.grid(row=2, column=0, columnspan=2, pady=30)

        # Привязываем Enter к кнопке
        self.root.bind('<Return>', lambda event: self.show_message())

    def show_message(self):
        username = self.username_entry.get().strip()
        animal = self.animal_entry.get().strip()

        if username and animal:
            message = f"Привет {username}, твое любимое животное {animal}"
            print(message)
            # Фокус на кнопку
            self.submit_button.focus()
        else:
            print("Пожалуйста, заполните оба поля")


if __name__ == "__main__":
    root = tk.Tk()
    app = AnimalApp(root)
    root.mainloop()