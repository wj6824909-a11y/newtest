print("===== 사칙연산 계산기 =====")

while True:
    print("\n1. 덧셈 (+)")
    print("2. 뺄셈 (-)")
    print("3. 곱셈 (*)")
    print("4. 나눗셈 (/)")
    print("0. 종료")

    choice = input("원하는 연산을 선택하세요 (0~4): ")

    if choice == "0":
        print("계산기를 종료합니다.")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("올바른 번호를 선택하세요.")
        continue

    try:
        num1 = float(input("첫 번째 숫자: "))
        num2 = float(input("두 번째 숫자: "))

        if choice == "1":
            result = num1 + num2
        elif choice == "2":
            result = num1 - num2
        elif choice == "3":
            result = num1 * num2
        elif choice == "4":
            if num2 == 0:
                print("0으로 나눌 수 없습니다.")
                continue
            result = num1 / num2

        print("계산 결과:", result)

    except ValueError:
        print("숫자를 정확하게 입력하세요.")
