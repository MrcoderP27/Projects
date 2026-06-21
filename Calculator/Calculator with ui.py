import tkinter as tk
import math

class CalculatorEngine:
    def evaluate(self,expression):
        try:
            # Safely evaluate the mathematical expression
            result = eval(
                expression,
                {"__builtins__": None},
                {"sqrt": math.sqrt}
            )
            return result
        except ZeroDivisionError:
            return "🚫 Error, cannot divide by zero"

#---------------------------------------------------------------#

class CalculatorApp:
    def __init__(self,root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("360x500")
        self.root.configure(bg="#1e1e1e")
        self.root.resizable(False,False)
    
        self.engine = CalculatorEngine()
        self.expression = ""

        self.create_display()
        self.create_buttons()
        self.root.bind("<Key>", self.key_press)

    def create_display(self):
        self.display = tk.Entry(
            self.root, 
            font = ("Arial", 24),
            bg = "#2d2d2d",
            fg = "white",
            bd = 0,
            relief = tk.FLAT,
            justify = "right"
            )
        
        self.display.pack(fill= tk.BOTH, padx = 10, pady = 20, ipady = 15)

#---------------------------------------------------------------#
    def on_button_click(self, value):
        self.expression += value
        self.display.delete(0,tk.END)
        self.display.insert(tk.END, self.expression)

    def clear(self):
        self.expression = ""
        self.display.delete(0,tk.END)
    
    def backspace(self):
        self.expression = self.expression[:-1]
        self.display.delete(0,tk.END)
        self.display.insert(tk.END, self.expression)

    def calculate(self):
        result= self.engine.evaluate(self.expression)
        self.expression = str(result)
        self.display.delete(0,tk.END)
        self.display.insert(tk.END, self.expression)

#---------------------------------------------------------------#

    def create_buttons(self):
        btn_frame = tk.Frame(self.root, bg = "#1e1e1e")
        btn_frame.pack(fill = tk.BOTH, expand= True)
        buttons = [
            ("(",0,0), (")",0,1), ("√",0,2), ("AC",0,3),
            ("7",1,0), ("8",1,1), ("9",1,2), ("/",1,3),
            ("4",2,0), ("5",2,1), ("6",2,2), ("*",2,3),
            ("1",3,0), ("2",3,1), ("3",3,2), ("-",3,3),
            ("0",4,0), (".",4,1), ("=",4,2), ("+",4,3),
        ]

        for text,row,column in buttons:
            self.create_button(btn_frame, text, row, column)

    def create_button(self, parent, text, row, column):
        bg = "#3c3f41"
        fg = "white"

        if text in "+-*/=":
            bg = "#ff9500"
        elif text in ("AC", "√"):
            bg = "#d9534f"

        btn = tk.Button(
            parent,
            text = text, 
            font = ("Arial", 18),
            bg = bg,
            fg = fg,
            bd = 0,
            activebackground= "#555",
            command= lambda t=text: self.handle_special(t)
        )

        btn.grid(row = row, column = column, sticky = "nsew", padx = 5, pady = 5)
        
        parent.grid_rowconfigure(row, weight = 1)
        parent.grid_columnconfigure(column, weight = 1)

    def handle_special(self, value):
        if value == "AC":
            self.clear()
        elif value == "=":
            self.calculate()
        elif value == "√":
            self.on_button_click("sqrt(")
        else :
             self.on_button_click(value)

    def key_press(self, event):
        key = event.keysym

        if key in ("Return", "Equal"):
            self.calculate()
        elif key == "BackSpace":
            self.backspace()
        elif key == "Escape":
            self.clear()
        elif key in ("plus", "minus", "asterisk", "slash", "period", "parenleft", "parenright"):
            mapping = {
                "plus" : "+",
                "minus" : "-",
                "asterisk" : "*",
                "slash" : "/",
                "period" : ".",
                "parenleft" : "(",
                "parenright" : ")"
                   }
            self.on_button_click(mapping[key])
        
        elif key.isdigit():
            self.on_button_click(key)

#---------------------------------------------------------------#

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()