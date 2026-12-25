import tkinter as tk
from tkinter import ttk, messagebox
import math
import sys

# Safe eval context
def safe_eval(expr):
    allowed_names = {k: v for k, v in math.__dict__.items() if not k.startswith("_")}
    allowed_names.update({
        'pi': math.pi,
        'e': math.e,
        'sqrt': math.sqrt,
        'log': math.log10,
        'ln': math.log,
        'sin': math.sin,
        'cos': math.cos,
        'tan': math.tan,
        'factorial': math.factorial,
        'abs': abs,
        'pow': pow
    })
    # Replace symbols for eval
    expr = expr.replace('^', '**')
    expr = expr.replace('÷', '/')
    expr = expr.replace('×', '*')
    expr = expr.replace('π', 'pi')
    expr = expr.replace('√', 'sqrt')
    expr = expr.replace('ln', 'ln')
    expr = expr.replace('log', 'log')
    expr = expr.replace('!', 'factorial')
    # Handle factorial
    while 'factorial' in expr:
        idx = expr.index('factorial')
        # Find the number before factorial
        num = ''
        i = idx - 1
        while i >= 0 and (expr[i].isdigit() or expr[i] == '.'):
            num = expr[i] + num
            i -= 1
        if num:
            expr = expr[:i+1] + f'factorial({num})' + expr[idx+9:]
        else:
            break
    try:
        return eval(expr, {"__builtins__": {}}, allowed_names)
    except Exception as e:
        return f"Error: {e}"

class Tooltip:
    def __init__(self, widget, text):
        self.widget = widget
        self.text = text
        self.tipwindow = None
        widget.bind("<Enter>", self.show_tip)
        widget.bind("<Leave>", self.hide_tip)

    def show_tip(self, event=None):
        if self.tipwindow or not self.text:
            return
        x, y, _, cy = self.widget.bbox("insert")
        x = x + self.widget.winfo_rootx() + 25
        y = y + cy + self.widget.winfo_rooty() + 25
        self.tipwindow = tw = tk.Toplevel(self.widget)
        tw.wm_overrideredirect(True)
        tw.wm_geometry(f"+{x}+{y}")
        label = tk.Label(tw, text=self.text, justify=tk.LEFT,
                         background="#ffffe0", relief=tk.SOLID, borderwidth=1,
                         font=("tahoma", "8", "normal"))
        label.pack(ipadx=1)

    def hide_tip(self, event=None):
        tw = self.tipwindow
        self.tipwindow = None
        if tw:
            tw.destroy()

class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Scientific Calculator")
        self.geometry("420x600")
        self.resizable(False, False)
        self.configure(bg="#222")
        self.dark_mode = True
        self.history = []
        self.create_widgets()
        self.bind_keys()

    def create_widgets(self):
        # Styles
        self.style = ttk.Style(self)
        self.set_theme()

        # Display
        self.display_var = tk.StringVar()
        self.display = ttk.Entry(self, textvariable=self.display_var, font=("Consolas", 22), justify='right')
        self.display.grid(row=0, column=0, columnspan=6, sticky="nsew", padx=8, pady=8, ipady=10)

        # History
        self.history_box = tk.Listbox(self, height=6, font=("Consolas", 12))
        self.history_box.grid(row=1, column=0, columnspan=6, sticky="nsew", padx=8, pady=(0,8))
        self.update_history()

        # Button layout
        buttons = [
            [ ('C', self.clear, 'Clear'), ('⌫', self.backspace, 'Delete last'), ('(', self.add_char, 'Open parenthesis'), (')', self.add_char, 'Close parenthesis'), ('History', self.show_history, 'Show calculation history'), ('Mode', self.toggle_mode, 'Toggle dark/light mode') ],
            [ ('7', self.add_char, '7'), ('8', self.add_char, '8'), ('9', self.add_char, '9'), ('÷', self.add_char, 'Divide'), ('π', self.add_char, 'Pi'), ('e', self.add_char, 'Euler number') ],
            [ ('4', self.add_char, '4'), ('5', self.add_char, '5'), ('6', self.add_char, '6'), ('×', self.add_char, 'Multiply'), ('^', self.add_char, 'Power'), ('√', self.add_char, 'Square root') ],
            [ ('1', self.add_char, '1'), ('2', self.add_char, '2'), ('3', self.add_char, '3'), ('-', self.add_char, 'Subtract'), ('log', self.add_char, 'Log base 10'), ('ln', self.add_char, 'Natural log') ],
            [ ('0', self.add_char, '0'), ('.', self.add_char, 'Decimal'), ('!', self.add_char, 'Factorial'), ('+', self.add_char, 'Add'), ('sin', self.add_char, 'Sine'), ('cos', self.add_char, 'Cosine') ],
            [ ('tan', self.add_char, 'Tangent'), ('=', self.calculate, 'Equals'), ]
        ]
        for r, row in enumerate(buttons, 2):
            for c, (text, cmd, tip) in enumerate(row):
                if text == '=':
                    btn = ttk.Button(self, text=text, command=cmd, style='Accent.TButton')
                else:
                    btn = ttk.Button(self, text=text, command=lambda t=text: cmd(t))
                btn.grid(row=r, column=c, sticky="nsew", padx=3, pady=3, ipadx=6, ipady=8)
                Tooltip(btn, tip)
        # Configure grid
        for i in range(6):
            self.grid_columnconfigure(i, weight=1)
        for i in range(8):
            self.grid_rowconfigure(i, weight=1)

    def set_theme(self):
        if self.dark_mode:
            self.style.theme_use('clam')
            self.style.configure('.', background='#222', foreground='#fff', fieldbackground='#222', bordercolor='#444')
            self.style.configure('TEntry', fieldbackground='#222', foreground='#fff')
            self.style.configure('TButton', background='#333', foreground='#fff')
            self.style.configure('Accent.TButton', background='#0078d7', foreground='#fff')
        else:
            self.style.theme_use('clam')
            self.style.configure('.', background='#f4f4f4', foreground='#222', fieldbackground='#fff', bordercolor='#ccc')
            self.style.configure('TEntry', fieldbackground='#fff', foreground='#222')
            self.style.configure('TButton', background='#e0e0e0', foreground='#222')
            self.style.configure('Accent.TButton', background='#0078d7', foreground='#fff')
        self.configure(bg='#222' if self.dark_mode else '#f4f4f4')

    def add_char(self, char):
        self.display_var.set(self.display_var.get() + str(char))

    def clear(self, _=None):
        self.display_var.set("")

    def backspace(self, _=None):
        self.display_var.set(self.display_var.get()[:-1])

    def calculate(self, _=None):
        expr = self.display_var.get()
        result = safe_eval(expr)
        if isinstance(result, float):
            result = round(result, 10)
        self.display_var.set(str(result))
        if not str(result).startswith("Error"):
            self.history.append(f"{expr} = {result}")
            self.update_history()

    def update_history(self):
        self.history_box.delete(0, tk.END)
        for item in self.history[-6:]:
            self.history_box.insert(tk.END, item)

    def show_history(self, _=None):
        messagebox.showinfo("History", "\n".join(self.history[-20:]) or "No history yet.")

    def toggle_mode(self, _=None):
        self.dark_mode = not self.dark_mode
        self.set_theme()

    def bind_keys(self):
        for key in '0123456789.+-*/()^':
            self.bind(key, lambda e, k=key: self.add_char(k))
        self.bind('<Return>', self.calculate)
        self.bind('<BackSpace>', self.backspace)
        self.bind('<Delete>', self.clear)
        self.bind('<Escape>', self.clear)
        self.bind('<Control-c>', self.clear)
        self.bind('<Control-C>', self.clear)
        # Scientific keys
        for key, val in [('s', 'sin('), ('c', 'cos('), ('t', 'tan('), ('l', 'log('), ('n', 'ln('), ('!', '!'), ('e', 'e'), ('p', 'π'), ('r', '√(')]:
            self.bind(key, lambda e, v=val: self.add_char(v))

if __name__ == "__main__":
    app = Calculator()
    app.mainloop()
