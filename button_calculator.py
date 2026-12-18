import tkinter as tk
from pathlib import Path

# 계산기 창 만들기
root = tk.Tk()
root.title("버튼형 사칙연산 계산기")
root.geometry("340x460")
root.resizable(False, False)
root.configure(bg="#172b4d")

# 아이콘 설정
icon = Path(__file__).parent / "icon.ico"

if icon.exists():
    root.iconbitmap(str(icon))

# 계산 상태
expression = ""
display_var = tk.StringVar(value="0")


# 버튼 클릭 기능
def click(value):
    global expression

    if value == "C":
        expression = ""
        display_var.set("0")
        return

    if value == "=":
        try:
            import ast
            import operator

            operators = {
                ast.Add: operator.add,
                ast.Sub: operator.sub,
                ast.Mult: operator.mul,
                ast.Div: operator.truediv
            }

            def calculate(node):
                if isinstance(node, ast.Expression):
                    return calculate(node.body)

                if isinstance(node, ast.Constant):
                    if type(node.value) in (int, float):
                        return node.value

                if isinstance(node, ast.UnaryOp):
                    if isinstance(node.op, ast.USub):
                        return -calculate(node.operand)

                if isinstance(node, ast.BinOp):
                    operation = operators.get(type(node.op))

                    if operation:
                        return operation(
                            calculate(node.left),
                            calculate(node.right)
                        )

                raise ValueError("잘못된 계산식")

            formula = expression.replace("×", "*")
            formula = formula.replace("÷", "/")
            formula = formula.replace("−", "-")

            result = calculate(ast.parse(formula, mode="eval"))

            if isinstance(result, float) and result.is_integer():
                result = int(result)

            expression = str(result)
            display_var.set(expression)

        except (ValueError, SyntaxError, ZeroDivisionError, OverflowError):
            expression = ""
            display_var.set("오류")

        return

    expression += value
    display_var.set(expression)


# 계산 결과 표시창
display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Arial", 28),
    justify="right",
    bg="#f0f7ff",
    fg="#14233d",
    state="readonly",
    readonlybackground="#f0f7ff",
    bd=0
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

        if text == "":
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
            command=lambda value=text: click(value)
        )

        button.grid(
            row=r,
            column=c,
            padx=4,
            pady=4,
            sticky="nsew"
        )

# 계산기 실행
root.mainloop()