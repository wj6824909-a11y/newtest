import tkinter as tk
from pathlib import Path
import sys


class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("사칙연산 계산기")
        self.root.geometry("340x440")
        self.root.resizable(False, False)
        self.root.configure(bg="#172b4d")

        # 아이콘 설정
        if getattr(sys, "frozen", False):
            base_path = Path(sys.executable).parent
        else:
            base_path = Path(__file__).parent

        icon_path = base_path / "icon.ico"

        if icon_path.exists():
            self.root.iconbitmap(str(icon_path))

        self.expression = ""
        self.display_var = tk.StringVar(value="0")

        # 계산 결과 화면
        display = tk.Entry(
            root,
            textvariable=self.display_var,
            font=("Arial", 28),
            justify="right",
            bd=0,
            bg="#f0f7ff",
            fg="#14233d",
            state="readonly",
            readonlybackground="#f0f7ff"
        )
        display.pack(
            fill="x",
            padx=15,
            pady=(20, 15),
            ipady=15
        )

        # 버튼 영역
        frame = tk.Frame(root, bg="#172b4d")
        frame.pack(expand=True, fill="both", padx=15, pady=10)

        buttons = [
            ["C", "÷", "×", "−"],
            ["7", "8", "9", "+"],
            ["4", "5", "6", "="],
            ["1", "2", "3", ""],
            ["0", ".", "", ""]
        ]

        for row in range(5):
            frame.grid_rowconfigure(row, weight=1)

        for col in range(4):
            frame.grid_columnconfigure(col, weight=1)

        for r, row in enumerate(buttons):
            for c, text in enumerate(row):
                if not text:
                    continue

                color = "#ffffff"

                if text in ["+", "−", "×", "÷", "C"]:
                    color = "#bfdbfe"

                if text == "=":
                    color = "#60a5fa"

                button = tk.Button(
                    frame,
                    text=text,
                    font=("Arial", 20, "bold"),
                    bg=color,
                    fg="#172b4d",
                    bd=0,
                    command=lambda value=text: self.click(value)
                )

                button.grid(
                    row=r,
                    column=c,
                    padx=4,
                    pady=4,
                    sticky="nsew"
                )

    def click(self, value):
        if value == "C":
            self.expression = ""
            self.display_var.set("0")
            return

        if value == "=":
            try:
                expression = self.expression.replace("×", "*")
                expression = expression.replace("÷", "/")
                expression = expression.replace("−", "-")

                # 허용된 숫자와 연산자만 계산
                import ast
                import operator

                ops = {
                    ast.Add: operator.add,
                    ast.Sub: operator.sub,
                    ast.Mult: operator.mul,
                    ast.Div: operator.truediv
                }

                def evaluate(node):
                    if isinstance(node, ast.Expression):
                        return evaluate(node.body)
                    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
                        return node.value
                    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
                        return -evaluate(node.operand)
                    if isinstance(node, ast.BinOp) and type(node.op) in ops:
                        return opsevaluate(node.left,
                            evaluate(node.right)
                        )
                    raise ValueError("잘못된 수식")

                result = evaluate(ast.parse(expression, mode="eval"))

                if not isinstance(result, (int, float)):
                    raise ValueError("잘못된 결과")

                self.expression = str(result)
                self.display_var.set(self.expression)

            except (ValueError, SyntaxError, ZeroDivisionError, OverflowError):
                self.expression = ""
                self.display_var.set("오류")
            return

        self.expression += value
        self.display_var.set(self.expression)


root = tk.Tk()
app = Calculator(root)
root.mainloop()