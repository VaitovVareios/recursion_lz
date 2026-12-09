def convert_to_base(num: int, base: int) -> str:
    # Проверяем, что основание системы счисления находится в допустимом диапазоне
    if not (2 <= base <= 16):
        raise ValueError("Problems... Основание должно быть от 2 до 16")

     # Если число отрицательное, ставим минус в начало и работаем с его положительной версией
    if num < 0:
        return "-" + convert_to_base(-num, base)

     # Алфавит символов для представления цифр от 0 до 15
    digits = "0123456789ABCDEF"

    if num < base:
        return digits[num]

    return convert_to_base(num // base, base) + digits[num % base]

def main():
    # Запрашиваем у пользователя исходные данные
    Number = int(input("Введите число: "))
    Base = int(input("Введите в какую систему счисления хотите перевести: "))
    print(f"Ответ: {convert_to_base(Number, Base)}")

if __name__ == "__main__":
    main()