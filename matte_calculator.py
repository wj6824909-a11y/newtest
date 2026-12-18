import tkinter as tk
import math

# ==========================
# 매트블랙 계산기
# ==========================

root = tk.Tk()
root.title("Matte Black Calculator")
root.geometry("360x510")
root.resizable(False, False)
root.configure(bg="#141414")

# 색상 설정
BG = "#141414"
DISPLAY_BG = "#090909"
NUMBER_BG = "#292929"
OP_BG = "#414141"
EQUAL_BG = "#C0C0C0"
TEXT = "#F5F5F5"

# 계산 상태
current = "0"
first_number = None
operator = None
new_number = True

# ==========================
# 계산 함수
# ==========================

def calculate(a, b, op):
    if op == "+":
        return a + b
    if op == "−":
        return a - b
    if op == "×":
        return a * b
    if op == "÷":
        if b == 0:
            raise ZeroDivisionError
        return a / b
    raise ValueError("잘못된 연산")

def format_number(value):
    if not math.isfinite(value):
        raise ValueError("계산 오류")
    return f"{value:.12g}"

def press(value):
    global current, first_number, operator, new_number

    if value == "C":
        current = "0"
        first_number = None
        operator = None
        new_number = True

    elif value in "0123456789.":
        if value == "." and "." in current and not new_number:
            return

        if new_number:
            current = "0." if value == "." else value
            new_number = False
        else:
            if len(current) >= 15:
                return
            current = value if current == "0" and value != "." else current + value

    elif value in ["+", "−", "×", "÷"]:
        try:
            if operator is not None and not new_number:
                result = calculate(first_number, float(current), operator)
                current = format_number(result)

            first_number = float(current)
            operator = value
            new_number = True

        except (ValueError, ZeroDivisionError, OverflowError):
            current = "Error"
            first_number = None
            operator = None
            new_number = True

    elif value == "=":
        if operator is not None:
            try:
                result = calculate(first_number, float(current), operator)
                current = format_number(result)
            except (ValueError, ZeroDivisionError, OverflowError):
                current = "Error"

            first_number = None
            operator = None
            new_number = True

    update_display()

# ==========================
# 화면 구성
# ==========================

canvas = tk.Canvas(
    root,
    width=360,
    height=510,
    bg=BG,
    highlightthickness=0
)
canvas.pack()

# 제목
canvas.create_text(
    180, 30,
    text="MATTE BLACK",
    fill="#9CA3AF",
    font=("Arial", 12, "bold")
)

# 계산 결과 화면
canvas.create_rectangle(
    20, 60, 340, 155,
    fill=DISPLAY_BG,
    outline="#333333",
    width=2
)

display_text = canvas.create_text(
    325, 108,
    text=current,
    fill=TEXT,
    font=("Arial", 34, "bold"),
    anchor="e"
)

def update_display():
    canvas.itemconfig(display_text, text=current)

# ==========================
# 버튼 생성
# ==========================

buttons = [
    ["C", "÷", "×", "−"],
    ["7", "8", "9", "+"],
    ["4", "5", "6", "="],
    ["1", "2", "3", ""],
    ["0", ".", "", ""]
]

button_positions = {}

start_x = 20
start_y = 180
button_w = 72
button_h = 58
gap = 10

for row_index, row in enumerate(buttons):
    for col_index, value in enumerate(row):
        if value == "":
            continue

        x1 = start_x + col_index * (button_w + gap)
        y1 = start_y + row_index * (button_h + gap)
        x2 = x1 + button_w
        y2 = y1 + button_h

        color = NUMBER_BG
        text_color = TEXT

        if value in ["C", "+", "−", "×", "÷"]:
            color = OP_BG

        if value == "=":
            color = EQUAL_BG
            text_color = BG

        # 둥근 모서리 버튼
        radius = 12

        canvas.create_polygon(
            x1 + radius, y1,
            x2 - radius, y1,
            x2, y1 + radius,
            x2, y2 - radius,
            x2 - radius, y2,
            x1 + radius, y2,
            x1, y2 - radius,
            x1, y1 + radius,
            smooth=True,
            fill=color,
            outline="#444444",
            width=1
        )

        canvas.create_text(
            (x1 + x2) / 2,
            (y1 + y2) / 2,
            text=value,
            fill=text_color,
            font=("Arial", 22, "bold")
        )

        button_positions[value] = (x1, y1, x2, y2)

# ==========================
# 마우스 클릭 이벤트
# ==========================

def on_click(event):
    for value, (x1, y1, x2, y2) in button_positions.items():
        if x1 <= event.x <= x2 and y1 <= event.y <= y2:
            press(value)
            break

canvas.bind("<Button-1>", on_click)

# ==========================
# 프로그램 실행
# ==========================

root.mainloop()