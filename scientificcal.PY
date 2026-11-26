import tkinter as tk
from tkinter import messagebox
import math


class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Scientific Calculator (FX-991)")
        self.root.geometry("440x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#0f172a")

        self.expression = ""
        self.is_degree_mode = True  # True = DEG, False = RAD

        # --- Top Header Bar ---
        self.header_frame = tk.Frame(self.root, bg="#0f172a")
        self.header_frame.pack(fill="x", padx=16, pady=(14, 6))

        tk.Label(
            self.header_frame,
            text="SCIENTIFIC FX-991",
            font=("Arial", 11, "bold"),
            fg="#64748b",
            bg="#0f172a",
        ).pack(side="left")

        self.mode_btn = tk.Button(
            self.header_frame,
            text="DEG",
            font=("Arial", 9, "bold"),
            bg="#3b82f6",
            fg="#ffffff",
            bd=0,
            padx=10,
            pady=3,
            cursor="hand2",
            command=self.toggle_deg_rad,
        )
        self.mode_btn.pack(side="right")

        # --- Screen / Display Frame ---
        self.display_frame = tk.Frame(self.root, bg="#1e293b", bd=1, relief="solid")
        self.display_frame.pack(fill="both", padx=16, pady=6)

        # Upper row: shows previous expression / function
        self.history_label = tk.Label(
            self.display_frame,
            text="",
            anchor="e",
            bg="#1e293b",
            fg="#94a3b8",
            font=("Arial", 11),
            padx=12,
            pady=4,
        )
        self.history_label.pack(fill="x")

        # Lower row: main large input / result display
        self.display_label = tk.Label(
            self.display_frame,
            text="0",
            anchor="e",
            bg="#1e293b",
            fg="#f8fafc",
            font=("Arial", 26, "bold"),
            padx=12,
            pady=10,
        )
        self.display_label.pack(fill="x")

        # --- Button Keypad Grid (6 Columns) ---
        self.grid_frame = tk.Frame(self.root, bg="#0f172a")
        self.grid_frame.pack(expand=True, fill="both", padx=14, pady=(6, 16))

        for i in range(7):
            self.grid_frame.rowconfigure(i, weight=1)
        for j in range(6):
            self.grid_frame.columnconfigure(j, weight=1)

        # Button definitions: (Text, Row, Column, Background Color, Command, Colspan)
        btn_defs = [
            # Row 0: Trigonometry, Logs, All Clear
            ("sin", 0, 0, "#312e81", lambda: self.apply_func("sin")),
            ("cos", 0, 1, "#312e81", lambda: self.apply_func("cos")),
            ("tan", 0, 2, "#312e81", lambda: self.apply_func("tan")),
            ("log", 0, 3, "#312e81", lambda: self.apply_func("log")),
            ("ln", 0, 4, "#312e81", lambda: self.apply_func("ln")),
            ("AC", 0, 5, "#dc2626", self.all_clear),
            # Row 1: Inverse Trig, Square Root, Power, Delete
            ("sin⁻¹", 1, 0, "#312e81", lambda: self.apply_func("asin")),
            ("cos⁻¹", 1, 1, "#312e81", lambda: self.apply_func("acos")),
            ("tan⁻¹", 1, 2, "#312e81", lambda: self.apply_func("atan")),
            ("√", 1, 3, "#312e81", lambda: self.apply_func("sqrt")),
            ("xʸ", 1, 4, "#312e81", lambda: self.append_str("**")),
            ("DEL", 1, 5, "#ea580c", self.delete_char),
            # Row 2: Powers, Factorial, Parentheses, Division
            ("x²", 2, 0, "#312e81", lambda: self.apply_func("sq")),
            ("x³", 2, 1, "#312e81", lambda: self.apply_func("cube")),
            ("n!", 2, 2, "#312e81", lambda: self.apply_func("fact")),
            ("(", 2, 3, "#334155", lambda: self.append_str("(")),
            (")", 2, 4, "#334155", lambda: self.append_str(")")),
            ("÷", 2, 5, "#d97706", lambda: self.append_str("/")),
            # Row 3: Pi Constant, Numbers (7, 8, 9), Percentage, Multiplication
            ("π", 3, 0, "#312e81", lambda: self.append_str(str(round(math.pi, 8)))),
            ("7", 3, 1, "#334155", lambda: self.append_str("7")),
            ("8", 3, 2, "#334155", lambda: self.append_str("8")),
            ("9", 3, 3, "#334155", lambda: self.append_str("9")),
            ("%", 3, 4, "#312e81", lambda: self.apply_func("percent")),
            ("×", 3, 5, "#d97706", lambda: self.append_str("*")),
            # Row 4: Euler's Constant e, Numbers (4, 5, 6), Reciprocal, Subtraction
            ("e", 4, 0, "#312e81", lambda: self.append_str(str(round(math.e, 8)))),
            ("4", 4, 1, "#334155", lambda: self.append_str("4")),
            ("5", 4, 2, "#334155", lambda: self.append_str("5")),
            ("6", 4, 3, "#334155", lambda: self.append_str("6")),
            ("¹/x", 4, 4, "#312e81", lambda: self.apply_func("recip")),
            ("−", 4, 5, "#d97706", lambda: self.append_str("-")),
            # Row 5: 10^x, Numbers (1, 2, 3), Negate (+/-), Addition
            ("10ˣ", 5, 0, "#312e81", lambda: self.apply_func("exp10")),
            ("1", 5, 1, "#334155", lambda: self.append_str("1")),
            ("2", 5, 2, "#334155", lambda: self.append_str("2")),
            ("3", 5, 3, "#334155", lambda: self.append_str("3")),
            ("±", 5, 4, "#312e81", lambda: self.apply_func("negate")),
            ("+", 5, 5, "#d97706", lambda: self.append_str("+")),
            # Row 6: Cube Root, Zero, Decimal Point, Equals
            ("∛", 6, 0, "#312e81", lambda: self.apply_func("cbrt")),
            ("0", 6, 1, "#334155", lambda: self.append_str("0"), 2),
            (".", 6, 3, "#334155", lambda: self.append_str(".")),
            ("=", 6, 4, "#2563eb", self.calculate, 2),
        ]

        for item in btn_defs:
            text = item[0]
            row = item[1]
            col = item[2]
            bg_col = item[3]
            cmd = item[4]
            colspan = item[5] if len(item) > 5 else 1

            btn = tk.Button(
                self.grid_frame,
                text=text,
                bg=bg_col,
                fg="#ffffff",
                font=("Arial", 12, "bold"),
                bd=0,
                cursor="hand2",
                activebackground="#475569",
                activeforeground="#ffffff",
                command=cmd,
            )
            btn.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=3, pady=3)

        # Bind keyboard shortcuts
        self.root.bind("<Key>", self.handle_keypress)

    def toggle_deg_rad(self):
        """Toggle between Degrees (DEG) and Radians (RAD) for trigonometry."""
        self.is_degree_mode = not self.is_degree_mode
        self.mode_btn.config(text="DEG" if self.is_degree_mode else "RAD")

    def append_str(self, val):
        """Append numbers, operators, or parentheses to current expression."""
        self.expression += val
        self.update_display()

    def update_display(self):
        """Update display label with readable mathematical symbols."""
        display_text = (
            self.expression.replace("**", "^").replace("*", "×").replace("/", "÷")
        )
        self.display_label.config(text=display_text if display_text else "0")

    def all_clear(self):
        """Clear all inputs and display."""
        self.expression = ""
        self.history_label.config(text="")
        self.update_display()

    def delete_char(self):
        """Remove last entered character."""
        self.expression = self.expression[:-1]
        self.update_display()

    def apply_func(self, fn_name):
        """Apply scientific function to the current evaluated value."""
        try:
            val = eval(self.expression) if self.expression else 0
            res = 0

            # Trigonometric functions
            if fn_name == "sin":
                rad = math.radians(val) if self.is_degree_mode else val
                res = math.sin(rad)
            elif fn_name == "cos":
                rad = math.radians(val) if self.is_degree_mode else val
                res = math.cos(rad)
            elif fn_name == "tan":
                rad = math.radians(val) if self.is_degree_mode else val
                res = math.tan(rad)
            elif fn_name == "asin":
                res = math.degrees(math.asin(val)) if self.is_degree_mode else math.asin(val)
            elif fn_name == "acos":
                res = math.degrees(math.acos(val)) if self.is_degree_mode else math.acos(val)
            elif fn_name == "atan":
                res = math.degrees(math.atan(val)) if self.is_degree_mode else math.atan(val)

            # Logarithms & Exponential
            elif fn_name == "log":
                res = math.log10(val)
            elif fn_name == "ln":
                res = math.log(val)
            elif fn_name == "exp10":
                res = 10 ** val

            # Powers and roots
            elif fn_name == "sqrt":
                res = math.sqrt(val)
            elif fn_name == "cbrt":
                res = val ** (1 / 3)
            elif fn_name == "sq":
                res = val ** 2
            elif fn_name == "cube":
                res = val ** 3
            elif fn_name == "recip":
                res = 1 / val

            # Miscellaneous
            elif fn_name == "fact":
                res = math.factorial(int(val))
            elif fn_name == "percent":
                res = val / 100
            elif fn_name == "negate":
                res = -val

            # Format result precision
            res = round(res, 8)
            if isinstance(res, float) and res.is_integer():
                res = int(res)

            self.history_label.config(text=f"{fn_name}({val}) =")
            self.expression = str(res)
            self.update_display()

        except Exception as err:
            messagebox.showerror("Math Error", str(err))

    def calculate(self):
        """Evaluate full arithmetic expression."""
        try:
            if not self.expression:
                  return

            result = round(eval(self.expression), 8)
            if isinstance(result, float) and result.is_integer():
                result = int(result)

            self.history_label.config(text=f"{self.expression} =")
            self.expression = str(result)
            self.update_display()

        except ZeroDivisionError:
            messagebox.showerror("Division Error", "Cannot divide by zero")
        except Exception:
            messagebox.showerror("Syntax Error", "Invalid mathematical expression")

    def handle_keypress(self, event):
        """Handle physical keyboard typing."""
        if event.char in "0123456789.()+-*/":
            self.append_str(event.char)
        elif event.char == "^":
            self.append_str("**")
        elif event.keysym in ("Return", "equal"):
            self.calculate()
        elif event.keysym == "BackSpace":
            self.delete_char()
        elif event.keysym == "Escape":
            self.all_clear()


if __name__ == "__main__":
    root = tk.Tk()
    app = ScientificCalculator(root)
    root.mainloop()