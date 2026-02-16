import tkinter as tk
from tkinter import simpledialog, messagebox

class ModernInputApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Modern Dashboard Input")
        self.root.geometry("700x450")
        self.root.configure(bg="#EEF1F7")

        self.create_layout()

    def create_layout(self):

        # ===== Top Bar =====
        topbar = tk.Frame(self.root, bg="#EEF1F7", height=60)
        topbar.pack(fill="x")

        tk.Label(
            topbar,
            text="Hello ! Tkinter",
            font=("Segoe UI", 18, "bold"),
            bg="#EEF1F7",
            fg="#333"
        ).pack(side="left", padx=30, pady=15)

        # ===== Main Card =====
        self.card = tk.Frame(self.root, bg="white")
        self.card.place(relx=0.5, rely=0.55, anchor="center",
                        width=420, height=260)

        tk.Label(
            self.card,
            text="What's your name",
            font=("Segoe UI", 15, "bold"),
            bg="white",
            fg="#333"
        ).pack(pady=20)

        self.result_label = tk.Label(
            self.card,
            text="No data entered",
            font=("Segoe UI", 11),
            bg="white",
            fg="#777"
        )
        self.result_label.pack(pady=10)

        tk.Button(
            self.card,
            text="Enter Your Name",
            font=("Segoe UI", 11, "bold"),
            bg="#4A90E2",
            fg="white",
            activebackground="#357ABD",
            activeforeground="white",
            bd=0,
            width=18,
            height=2,
            command=self.get_input
        ).pack(pady=20)

    def get_input(self):
        name = simpledialog.askstring(
            "Input",
            "Please enter your name:"
        )

        if name:
            self.result_label.config(text=f"Hello, {name} 👋")
            messagebox.showinfo("Success", "Information saved successfully!")
        else:
            messagebox.showwarning("Warning", "No name entered")

if __name__ == "__main__":
    root = tk.Tk()
    app = ModernInputApp(root)
    root.mainloop()
