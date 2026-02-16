import tkinter as tk
from tkinter import messagebox

class SimpleCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Calculator")
        self.root.geometry("350x280")
        self.root.configure(bg="#F5F6FA")

        self.create_widgets()

    def create_widgets(self):

        main_frame = tk.Frame(self.root, bg="#F5F6FA")
        main_frame.pack(expand=True)

        font_style = ("Segoe UI", 11)

        # Number 1
        tk.Label(main_frame, text="Number 1",
                 font=font_style, bg="#F5F6FA").grid(row=0, column=0, pady=10, sticky="w")

        self.n1 = tk.Entry(main_frame, font=font_style, width=20)
        self.n1.grid(row=0, column=1, pady=10, padx=10)

        # Number 2
        tk.Label(main_frame, text="Number 2",
                 font=font_style, bg="#F5F6FA").grid(row=1, column=0, pady=10, sticky="w")

        self.n2 = tk.Entry(main_frame, font=font_style, width=20)
        self.n2.grid(row=1, column=1, pady=10, padx=10)

        # Buttons Frame
        btn_frame = tk.Frame(main_frame, bg="#F5F6FA")
        btn_frame.grid(row=2, column=0, columnspan=2, pady=15)

        operators = [
            ("+", self.add),
            ("-", self.sub),
            ("×", self.mul),
            ("÷", self.div)
        ]

        for i, (text, cmd) in enumerate(operators):
            tk.Button(
                btn_frame,
                text=text,
                font=("Segoe UI", 12),
                width=5,
                height=1,
                bg="#4A90E2",
                fg="white",
                bd=0,
                command=cmd
            ).grid(row=0, column=i, padx=8)

        # Result
        self.result = tk.Label(
            main_frame,
            text="Result:",
            font=("Segoe UI", 12, "bold"),
            bg="#F5F6FA",
            fg="#333"
        )
        self.result.grid(row=3, column=0, columnspan=2, pady=15)

    def get_numbers(self):
        try:
            return float(self.n1.get()), float(self.n2.get())
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers")
            return None, None

    def format_result(self, value):
        return int(value) if value.is_integer() else round(value, 4)

    def add(self):
        a, b = self.get_numbers()
        if a is not None:
            self.result.config(text=f"Result: {self.format_result(a + b)}")

    def sub(self):
        a, b = self.get_numbers()
        if a is not None:
            self.result.config(text=f"Result: {self.format_result(a - b)}")

    def mul(self):
        a, b = self.get_numbers()
        if a is not None:
            self.result.config(text=f"Result: {self.format_result(a * b)}")

    def div(self):
        a, b = self.get_numbers()
        if a is not None:
            if b != 0:
                self.result.config(text=f"Result: {self.format_result(a / b)}")
            else:
                messagebox.showerror("Error", "Cannot divide by zero")


if __name__ == "__main__":
    root = tk.Tk()
    app = SimpleCalculator(root)
    root.mainloop()
