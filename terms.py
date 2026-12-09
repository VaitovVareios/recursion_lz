def longest_palindrome(s):
    # строка из 0 или 1 буквы всегда палиндром
    if len(s) <= 1:
        return s

    # Если первая и последняя буквы совпадают, проверяем середину строки
    if s[0] == s[-1]:
        seredina = longest_palindrome(s[1:-1])
        if len(seredina) == len(s) - 2:
            return s
    
    # Если слово целиком не палиндром, отбрасываем по очереди крайние буквы
    bez_pervoi = longest_palindrome(s[1:])
    bez_poslednei = longest_palindrome(s[:-1])

    # Возвращаем тот вариант, который длиннее
    if len(bez_pervoi) >= len(bez_poslednei):
        return bez_pervoi
    else:
        return bez_poslednei

def main():
    word = input("Введите слово: ")
    print(longest_palindrome(word))

if __name__ == "__main__":
    main()