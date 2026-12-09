def gcd(a: int, b: int) -> int:
    # Используем модули чисел, чтобы корректно работать с отрицательными значениями
    a, b = abs(a), abs(b)

    if b == 0:
        return a

    return gcd(b, a % b)

def main():
    num1 = int(input("Введите первое число: "))
    num2 = int(input("Введите второе число: "))
    result = gcd(num1, num2)
    print(f"gcd({num1}, {num2}) = {result}")

if __name__ == "__main__":
    main()
