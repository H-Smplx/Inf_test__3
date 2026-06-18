"""
Задание №3, Вариант 13.
Вычисление N значений функции Y для X,
изменяющегося от X1 с шагом dX.
Y = A - sqrt(A^2 - (x-A)^2), при x < A
Y = A * (x-A)^(3/2), при x >= A
"""
import math
import sys

def calculate_y(x, A):
    """
    Вычисляет значение функции Y(x) для заданного A.
    Возвращает tuple: (значение_Y, сообщение_об_ошибке)
    """
    if x < A:
        # Первая ветка: A - sqrt(A^2 - (x-A)^2)
        expr = A**2 - (x - A)**2
        if expr < 0:
            return None, "Ошибка: отрицательное значение под корнем."
        else:
            y = A - math.sqrt(expr)
            return y, None
    else:  # x >= A
        # Вторая ветка: A * (x-A)^(3/2)
        base = x - A
        if base < 0:
            return None, "Ошибка: отрицательное основание при возведении в дробную степень."
        else:
            y = A * (base ** (3/2))
            return y, None

def main():
    print("=" * 60)
    print("Задание №3. Вычисление таблицы значений функции.")
    print("=" * 60)

    # Ввод данных
    try:
        A = float(input("Введите параметр A: "))
        X1 = float(input("Введите начальное значение X1: "))
        dX = float(input("Введите шаг dX: "))
        N = int(input("Введите количество точек N: "))
    except ValueError:
        print("Ошибка ввода! Убедитесь, что данные введены корректно.")
        sys.exit(1)

    if N <= 0:
        print("Количество точек N должно быть больше 0.")
        sys.exit(1)

    # Вывод заголовка таблицы
    print("\n" + "-" * 60)
    print(f"{'№':^5} | {'X':^20} | {'Y':^25}")
    print("-" * 60)

    x = X1
    for i in range(1, N + 1):
        y, error_msg = calculate_y(x, A)

        if error_msg:
            print(f"{i:^5} | {x:^20.4f} | {error_msg:^25}")
        else:
            print(f"{i:^5} | {x:^20.4f} | {y:^25.6f}")

        x += dX

    print("-" * 60)

if __name__ == "__main__":
    main()