"""
GUI Calculator using Tkinter
Full-featured calculator with number buttons and operations
"""

import tkinter as tk
from tkinter import font

class CalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        # Variable to store the expression
        self.expression = ""
        
        # Configure style
        self.root.configure(bg="#2c3e50")
        
        # Create display
        self.display = tk.Entry(
            root,
            font=("Arial", 24),
            borderwidth=2,
            relief="solid",
            justify="right",
            bg="#ecf0f1",
            fg="#2c3e50"
        )
        self.display.pack(padx=10, pady=20, fill="both", ipady=20)
        
        # Create buttons frame
        buttons_frame = tk.Frame(root, bg="#2c3e50")
        buttons_frame.pack(padx=10, pady=10, fill="both", expand=True)
        
        # Button layout
        buttons = [
            ('7', 0, 0), ('8', 0, 1), ('9', 0, 2), ('/', 0, 3),
            ('4', 1, 0), ('5', 1, 1), ('6', 1, 2), ('*', 1, 3),
            ('1', 2, 0), ('2', 2, 1), ('3', 2, 2), ('-', 2, 3),
            ('0', 3, 0), ('.', 3, 1), ('=', 3, 2), ('+', 3, 3),
            ('C', 4, 0), ('CE', 4, 1), ('←', 4, 2), ('√', 4, 3),
        ]
        
        # Create buttons
        for (text, row, col) in buttons:
            self.create_button(buttons_frame, text, row, col)
    
    def create_button(self, parent, text, row, col):
        """Create a calculator button"""
        # Color scheme
        if text == '=':
            bg_color = "#27ae60"
            fg_color = "white"
        elif text in ['C', 'CE', '←']:
            bg_color = "#e74c3c"
            fg_color = "white"
        elif text in ['/', '*', '-', '+', '√']:
            bg_color = "#3498db"
            fg_color = "white"
        else:
            bg_color = "#34495e"
            fg_color = "white"
        
        button = tk.Button(
            parent,
            text=text,
            font=("Arial", 18),
            bg=bg_color,
            fg=fg_color,
            activebackground="#2c3e50",
            activeforeground="white",
            relief="raised",
            borderwidth=2,
            command=lambda: self.on_button_click(text)
        )
        button.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")
        
        # Configure grid weights
        parent.grid_rowconfigure(row, weight=1)
        parent.grid_columnconfigure(col, weight=1)
    
    def on_button_click(self, char):
        """Handle button clicks"""
        if char == 'C':
            self.expression = ""
        elif char == 'CE':
            self.expression = self.expression[:-1]
        elif char == '←':
            self.expression = self.expression[:-1]
        elif char == '=':
            try:
                result = eval(self.expression)
                self.expression = str(result)
            except:
                self.expression = "Error"
        elif char == '√':
            try:
                result = float(self.expression) ** 0.5
                self.expression = str(result)
            except:
                self.expression = "Error"
        else:
            self.expression += char
        
        self.update_display()
    
    def update_display(self):
        """Update the display"""
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)

if __name__ == "__main__":
    root = tk.Tk()
    calculator = CalculatorGUI(root)
    root.mainloop()
