def sumDiv(n: int, current: int = 1) -> int:
    # Делители числа не могут быть больше его половины
    if current > n // 2:
        return 0
    
    # Если current делит n без остатка, добавляем его к сумме
    divisor = current if n % current == 0 else 0
    return divisor + sumDiv(n, current + 1)

def is_perfect_number(n: int) -> bool:
    # Совершенными могут быть только натуральные числа больше 1
    if n <= 1:
        return False
    
    return sumDiv(n) == n

def main():
    num = int(input("Введите число для проверки: "))
    print(f"is_perfect_number({num}) = {is_perfect_number(num)}")

if __name__ == "__main__":
    main()