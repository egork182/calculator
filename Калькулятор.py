import customtkinter as ctk


class Calculator(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.geometry("300x400")
        self.title("Calculator")
        ctk.set_appearance_mode("dark")

        self.entry = ctk.CTkEntry(self, height=50, font=("Arial", 24), justify="right")
        self.entry.pack(fill="x", padx=10, pady=10)

        self.btn_frame = ctk.CTkFrame(self)
        self.btn_frame.pack(fill="both", expand=True,padx=10, pady=10)

        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '.', '0', '+', '='
        ]
        row = 0
        col = 0

        for btn_text in buttons:
            if btn_text == '=':
                cmd = self.calculate
                color = '#2cc985'
                hover = '#229a65'
            else:
                cmd = lambda x=btn_text: self.on_click(x)
                color = None
                hover = None

            button = ctk.CTkButton(self.btn_frame, text=btn_text, command=cmd, font=("Arial", 18), fg_color=color, hover_color=hover)
            button.grid(row=row, column= col, padx=3, pady=3)

            col += 1
            if col > 3:
                col = 0
                row += 1

        for i in range(4):
            self.btn_frame.grid_columnconfigure(i, weight=1)
        for i in range(4):
            self.btn_frame.grid_rowconfigure(i, weight=1)

    def on_click(self, char):
        self.entry.insert("end", char)

    def calculate(self):
        try:
            result = eval(self.entry.get())
            self.entry.delete(0, "end")
            self.entry.insert(0, str(result))
        except:
            self.entry.delete(0, "end")
            self.entry.insert(0, 'Error')


app = Calculator()
app.mainloop()