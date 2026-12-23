# -*- coding: utf-8 -*-
"""
Практические работы 1–3.
Все варианты (1–4) в одном консольном приложении.
"""

import argparse
from datetime import datetime


# ============================================================
# ОБЩИЕ ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ
# ============================================================

def log_error(exc: Exception, message: str) -> None:
    """Записывает ошибку в errors.log в режиме добавления."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("errors.log", "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {type(exc).__name__}:\n")
        f.write(f"{exc}\n")
        f.write(f"Message: {message}\n\n")


def get_float(prompt: str, allow_negative: bool = True) -> float:
    """Запрашивает число с плавающей точкой с проверкой."""
    while True:
        raw = input(prompt).strip().replace(",", ".")
        try:
            value = float(raw)
            if not allow_negative and value < 0:
                print("Ошибка: значение не может быть отрицательным. Попробуйте снова.")
                continue
            return value
        except ValueError:
            print("Ошибка: введите корректное число. Попробуйте снова.")


def get_int(prompt: str) -> int:
    """Запрашивает целое число с проверкой."""
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Ошибка: введите целое число. Попробуйте снова.")


def get_positive_int(prompt: str) -> int:
    """Запрашивает положительное целое число."""
    while True:
        value = get_int(prompt)
        if value <= 0:
            print("Ошибка: число должно быть положительным. Попробуйте снова.")
            continue
        return value


def get_non_empty_string(prompt: str) -> str:
    """Запрашивает непустую строку."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Ошибка: строка не может быть пустой. Попробуйте снова.")


def pause() -> None:
    input("\nНажмите Enter, чтобы вернуться в меню...")


# ============================================================
# ВАРИАНТ 1. КОНСОЛЬНЫЙ КАЛЬКУЛЯТОР
# ============================================================

def read_calc_number(prompt: str) -> float:
    """Запрашивает число для калькулятора с проверкой."""
    while True:
        raw = input(prompt).strip().replace(",", ".")
        try:
            return float(raw)
        except ValueError:
            print("Ошибка: некорректный ввод числа. Попробуйте снова.")


def read_calc_operation() -> str:
    """Запрашивает операцию калькулятора с проверкой."""
    allowed = ("+", "-", "*", "/", "//", "%", "^")
    while True:
        op = input("Введите операцию: ").strip()
        if op in allowed:
            return op
        print("Ошибка: неправильная математическая операция. "
              "Допустимы: + - * / // % ^")


def ask_continue_calc() -> bool:
    """Спрашивает, продолжить ли вычисления."""
    while True:
        answer = input("Хотите выполнить ещё одну операцию? (да/нет): ").strip().lower()
        if answer == "да":
            return True
        if answer == "нет":
            return False
        print("Ошибка: введите 'да' или 'нет'.")


def perform_one_calculation() -> None:
    """Выполняет одно вычисление с обработкой ошибок."""
    a = read_calc_number("Введите первое число: ")
    op = read_calc_operation()
    b = read_calc_number("Введите второе число: ")

    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        if b == 0:
            print("Ошибка: деление на ноль невозможно.")
            return
        result = a / b
    elif op == "//":
        if b == 0:
            print("Ошибка: целочисленное деление на ноль невозможно.")
            return
        result = a // b
    elif op == "%":
        if b == 0:
            print("Ошибка: остаток от деления на ноль невозможен.")
            return
        result = a % b
    elif op == "^":
        result = a ** b
    else:
        print(f"Ошибка: неизвестная операция '{op}'.")
        return

    print(f"\nРезультат: {result}\n")


def variant1_calculator() -> None:
    print("\n" + "=" * 50)
    print("ВАРИАНТ 1. КОНСОЛЬНЫЙ КАЛЬКУЛЯТОР")
    print("=" * 50)
    print("Операции: +  -  *  /  //  %  ^")

    while True:
        perform_one_calculation()
        if not ask_continue_calc():
            print("Работа программы завершена.")
            break

    pause()


def run_calculator_cli(args) -> None:
    """CLI-режим калькулятора (Вариант 1, ПР3)."""
    operations = {
        "add": lambda a, b: a + b,
        "subtract": lambda a, b: a - b,
        "multiply": lambda a, b: a * b,
        "divide": lambda a, b: a / b,
    }

    try:
        a = float(args.first)
        b = float(args.second)
    except ValueError as exc:
        log_error(exc, "Error while converting input to float.")
        print("Ошибка: некорректный ввод числа.")
        return

    if args.operation not in operations:
        exc = ValueError(f"Unknown operation: {args.operation}")
        log_error(exc, "Error while selecting mathematical operation.")
        print(f"Ошибка: неизвестная операция '{args.operation}'.")
        return

    try:
        result = operations[args.operation](a, b)
    except ZeroDivisionError as exc:
        log_error(exc, "Error while performing division.")
        print("Ошибка: деление на ноль невозможно.")
        return

    precision = args.precision if args.precision is not None else 2
    result_str = f"{result:.{precision}f}"

    if args.verbose:
        print(f"First number: {a}")
        print(f"Second number: {b}")
        print(f"Operation: {args.operation}")
        print(f"Result: {result_str}")
    else:
        print(f"Result: {result_str}")


# ============================================================
# ВАРИАНТ 2. КОНВЕРТЕР ЕДИНИЦ
# ============================================================

def read_converter_choice() -> str:
    """Запрашивает номер преобразования с проверкой."""
    allowed = ("1", "2", "3", "4", "5", "6", "7", "8")
    while True:
        choice = input("Ваш выбор: ").strip()
        if choice in allowed:
            return choice
        print("Ошибка: неизвестный номер преобразования. Допустимы: 1–8")


def ask_continue_converter() -> bool:
    """Спрашивает, продолжить ли преобразования."""
    while True:
        answer = input("Выполнить ещё одно преобразование? (да/нет): ").strip().lower()
        if answer == "да":
            return True
        if answer == "нет":
            return False
        print("Ошибка: введите 'да' или 'нет'.")


def perform_one_conversion() -> None:
    """Выполняет одно преобразование."""
    print("\n1. Градус Цельсия -> Градус Фаренгейта")
    print("2. Километры -> Мили")
    print("3. Килограммы -> Фунты")
    print("4. Метры -> Футы")
    print("5. Мили -> Километры")
    print("6. Фунты -> Килограммы")
    print("7. Литры -> Галлоны")
    print("8. Мегабайты -> Гигабайты")

    choice = read_converter_choice()

    if choice == "1":
        c = get_float("Введите температуру: ")
        f = c * 9 / 5 + 32
        print(f"{c} C = {f} F")
    elif choice == "2":
        km = get_float("Введите расстояние в километрах: ")
        miles = km * 0.621371
        print(f"{km} км = {miles} миль")
    elif choice == "3":
        kg = get_float("Введите массу в килограммах: ")
        pounds = kg * 2.20462
        print(f"{kg} кг = {pounds} фунтов")
    elif choice == "4":
        m = get_float("Введите длину в метрах: ")
        feet = m * 3.28084
        print(f"{m} м = {feet} футов")
    elif choice == "5":
        miles = get_float("Введите расстояние в милях: ")
        km = miles / 0.621371
        print(f"{miles} миль = {km} км")
    elif choice == "6":
        pounds = get_float("Введите массу в фунтах: ")
        kg = pounds / 2.20462
        print(f"{pounds} фунтов = {kg} кг")
    elif choice == "7":
        liters = get_float("Введите объём в литрах: ")
        gallons = liters * 0.264172
        print(f"{liters} л = {gallons} галлонов")
    elif choice == "8":
        mb = get_float("Введите объём в мегабайтах: ")
        gb = mb / 1024
        print(f"{mb} МБ = {gb} ГБ")


def variant2_converter() -> None:
    print("\n" + "=" * 50)
    print("ВАРИАНТ 2. КОНВЕРТЕР ЕДИНИЦ")
    print("=" * 50)

    while True:
        perform_one_conversion()
        if not ask_continue_converter():
            print("Работа программы завершена.")
            break

    pause()


def run_converter_cli(args) -> None:
    """CLI-режим конвертера (Вариант 2, ПР3)."""
    conversions = {
        "celsius-fahrenheit": ("Celsius -> Fahrenheit", lambda x: x * 9 / 5 + 32),
        "km-miles": ("Kilometers -> Miles", lambda x: x * 0.621371),
        "kg-pounds": ("Kilograms -> Pounds", lambda x: x * 2.20462),
        "m-feet": ("Meters -> Feet", lambda x: x * 3.28084),
        "liters-gallons": ("Liters -> Gallons", lambda x: x * 0.264172),
    }

    if args.list:
        print("Доступные преобразования:")
        for key, (title, _) in conversions.items():
            print(f"  {key} — {title}")
        return

    if args.conversion is None:
        exc = ValueError("Conversion type is required.")
        log_error(exc, "Error while selecting conversion type.")
        print("Ошибка: не указан тип преобразования. Используйте --conversion.")
        return

    if args.conversion not in conversions:
        exc = ValueError(f"Unknown conversion: {args.conversion}")
        log_error(exc, "Error while selecting conversion type.")
        print(f"Ошибка: неизвестный тип преобразования '{args.conversion}'.")
        return

    try:
        value = float(args.value)
    except ValueError as exc:
        log_error(exc, "Error while converting input to float.")
        print("Ошибка: некорректное входное значение.")
        return

    title, func = conversions[args.conversion]
    result = func(value)
    precision = args.precision if args.precision is not None else 2
    result_str = f"{result:.{precision}f}"

    print(f"Input value: {value}")
    print(f"Conversion: {title}")
    print(f"Result: {result_str}")


# ============================================================
# ВАРИАНТ 3. ПРОВЕРКА ХАРАКТЕРИСТИК ЧИСЛА
# ============================================================

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def count_digits(n: int) -> int:
    return len(str(abs(n)))


def is_perfect_square(n: int) -> bool:
    """Проверяет, является ли число полным квадратом."""
    if n < 0:
        return False
    root = int(n ** 0.5)
    return root * root == n


def ask_continue_number() -> bool:
    """Спрашивает, проверить ли ещё одно число."""
    while True:
        answer = input("Проверить ещё одно число? (да/нет): ").strip().lower()
        if answer == "да":
            return True
        if answer == "нет":
            return False
        print("Ошибка: введите 'да' или 'нет'.")


def perform_one_number_check() -> None:
    """Анализирует одно число."""
    number = get_int("Введите число: ")

    if number > 0:
        sign = "Положительное: да"
    elif number < 0:
        sign = "Положительное: нет (отрицательное)"
    else:
        sign = "Положительное: нет (ноль)"

    print("\n" + "-" * 40)
    print(f"Ваше число: {number}")
    print(sign)
    print(f"Четное: {'да' if number % 2 == 0 else 'нет'}")
    print(f"Делится на 3: {'да' if number % 3 == 0 else 'нет'}")
    print(f"Делится на 5: {'да' if number % 5 == 0 else 'нет'}")
    print(f"Простое: {'да' if is_prime(number) else 'нет'}")
    print(f"Количество цифр: {count_digits(number)}")
    print(f"Полный квадрат: {'да' if is_perfect_square(number) else 'нет'}")
    print("-" * 40)


def variant3_number_check() -> None:
    print("\n" + "=" * 50)
    print("ВАРИАНТ 3. ПРОВЕРКА ХАРАКТЕРИСТИК ЧИСЛА")
    print("=" * 50)

    while True:
        perform_one_number_check()
        if not ask_continue_number():
            print("Работа программы завершена.")
            break

    pause()


def run_number_cli(args) -> None:
    """CLI-режим анализа числа (Вариант 3, ПР3)."""
    try:
        number = int(args.number)
    except ValueError as exc:
        log_error(exc, "Error while converting input to int.")
        print("Ошибка: некорректный ввод числа.")
        return

    print(f"Number: {number}")

    if args.all:
        print(f"Positive: {'Yes' if number > 0 else 'No'}")
        print(f"Even: {'Yes' if number % 2 == 0 else 'No'}")
        print(f"Divisible by 3: {'Yes' if number % 3 == 0 else 'No'}")
        print(f"Divisible by 5: {'Yes' if number % 5 == 0 else 'No'}")
        print(f"Prime: {'Yes' if is_prime(number) else 'No'}")
        print(f"Perfect square: {'Yes' if is_perfect_square(number) else 'No'}")
        print(f"Number of digits: {count_digits(number)}")
        return

    if args.prime:
        print(f"Prime: {'Yes' if is_prime(number) else 'No'}")
    if args.even:
        print(f"Even: {'Yes' if number % 2 == 0 else 'No'}")
    if args.square:
        print(f"Perfect square: {'Yes' if is_perfect_square(number) else 'No'}")

    if not (args.prime or args.even or args.square):
        print(f"Positive: {'Yes' if number > 0 else 'No'}")
        print(f"Even: {'Yes' if number % 2 == 0 else 'No'}")
        print(f"Divisible by 3: {'Yes' if number % 3 == 0 else 'No'}")
        print(f"Divisible by 5: {'Yes' if number % 5 == 0 else 'No'}")
        print(f"Prime: {'Yes' if is_prime(number) else 'No'}")
        print(f"Perfect square: {'Yes' if is_perfect_square(number) else 'No'}")
        print(f"Number of digits: {count_digits(number)}")


# ============================================================
# ВАРИАНТ 4. РАСЧЁТ СТОИМОСТИ ПОКУПКИ
# ============================================================

def get_discount_percent(total: float) -> float:
    if total >= 15000:
        return 15.0
    if total >= 10000:
        return 10.0
    if total >= 5000:
        return 5.0
    return 0.0


def format_money(value: float) -> str:
    return f"{value:.2f}"


def ask_add_more_product() -> bool:
    """Спрашивает, добавить ли ещё один товар."""
    while True:
        answer = input("Добавить ещё один товар? (да/нет): ").strip().lower()
        if answer == "да":
            return True
        if answer == "нет":
            return False
        print("Ошибка: введите 'да' или 'нет'.")


def read_product() -> tuple:
    """Запрашивает данные одного товара с проверками."""
    name = get_non_empty_string("Товар: ")
    price = get_float("Цена: ", allow_negative=False)
    quantity = get_positive_int("Количество: ")
    return name, price, quantity


def variant4_purchase() -> None:
    print("\n" + "=" * 50)
    print("ВАРИАНТ 4. РАСЧЁТ СТОИМОСТИ ПОКУПКИ")
    print("=" * 50)

    products = []

    while True:
        name, price, quantity = read_product()
        products.append((name, price, quantity))

        if not ask_add_more_product():
            break

    subtotal = 0.0
    print("\n" + "-" * 50)
    print("СОСТАВ ПОКУПКИ:")
    for name, price, quantity in products:
        item_total = price * quantity
        subtotal += item_total
        print(f"{name}: {format_money(item_total)}")

    discount_percent = get_discount_percent(subtotal)
    discount_amount = subtotal * discount_percent / 100.0
    final_price = subtotal - discount_amount

    print("-" * 50)
    print(f"Общая стоимость: {format_money(subtotal)}")
    print(f"Скидка в процентах: {discount_percent:.0f}%")
    print(f"Размер скидки: {format_money(discount_amount)}")
    print(f"Итоговая стоимость: {format_money(final_price)}")
    print("-" * 50)

    pause()


def run_purchase_cli(args) -> None:
    """CLI-режим расчёта покупки (Вариант 4, ПР3)."""
    try:
        price = float(args.price)
        if price < 0:
            raise ValueError("Price must be non-negative.")
    except ValueError as exc:
        log_error(exc, "Error while converting price to float.")
        print("Ошибка: некорректная цена.")
        return

    try:
        quantity = int(args.quantity)
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
    except ValueError as exc:
        log_error(exc, "Error while converting quantity to int.")
        print("Ошибка: некорректное количество.")
        return

    try:
        discount = float(args.discount) if args.discount is not None else None
        if discount is not None and not (0 <= discount <= 100):
            raise ValueError("Discount must be between 0 and 100.")
    except ValueError as exc:
        log_error(exc, "Error while validating discount.")
        print("Ошибка: некорректный размер скидки.")
        return

    subtotal = price * quantity

    if discount is None:
        discount = get_discount_percent(subtotal)

    discount_amount = subtotal * discount / 100.0
    final_price = subtotal - discount_amount
    currency = args.currency

    print(f"Product: {args.name}")
    print(f"Price: {price}")
    print(f"Quantity: {quantity}")
    print(f"\nTotal price: {subtotal:.2f} {currency}")
    print(f"Discount: {discount:.0f}%")
    print(f"Discount amount: {discount_amount:.2f} {currency}")
    print(f"Final price: {final_price:.2f} {currency}")

    if args.verbose:
        print("\n--- Подробная информация ---")
        print(f"Цена за единицу: {price:.2f} {currency}")
        print(f"Количество: {quantity}")
        print(f"Скидка: {discount:.0f}%")
        print(f"Экономия: {discount_amount:.2f} {currency}")
        print(f"Средняя цена за единицу: {final_price / quantity:.2f} {currency}")


# ============================================================
# ГЛАВНОЕ МЕНЮ (ИНТЕРАКТИВНЫЙ РЕЖИМ)
# ============================================================

def interactive_menu() -> None:
    while True:
        print("\n" + "=" * 50)
        print("ПРАКТИЧЕСКАЯ РАБОТА 1 — ГЛАВНОЕ МЕНЮ")
        print("=" * 50)
        print("1. Консольный калькулятор (Вариант 1)")
        print("2. Конвертер единиц (Вариант 2)")
        print("3. Проверка характеристик числа (Вариант 3)")
        print("4. Расчёт стоимости покупки (Вариант 4)")
        print("0. Выход")

        choice = input("Выберите пункт меню: ").strip()

        if choice == "1":
            variant1_calculator()
        elif choice == "2":
            variant2_converter()
        elif choice == "3":
            variant3_number_check()
        elif choice == "4":
            variant4_purchase()
        elif choice == "0":
            print("Выход из программы. До свидания!")
            break
        else:
            print("Ошибка: неизвестный пункт меню. Попробуйте снова.")


# ============================================================
# ARGPARSE
# ============================================================

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Практические работы №1–№3: калькулятор, конвертер, анализ числа, покупка."
    )
    subparsers = parser.add_subparsers(dest="command")

    p1 = subparsers.add_parser("calc", help="Калькулятор (Вариант 1)")
    p1.add_argument("first", help="Первое число")
    p1.add_argument("second", help="Второе число")
    p1.add_argument("--operation", required=True,
                    choices=["add", "subtract", "multiply", "divide"],
                    help="Математическая операция")
    p1.add_argument("--precision", type=int, default=2,
                    help="Количество знаков после запятой")
    p1.add_argument("--verbose", action="store_true",
                    help="Подробный вывод")

    p2 = subparsers.add_parser("convert", help="Конвертер единиц (Вариант 2)")
    p2.add_argument("value", nargs="?", help="Преобразуемое значение")
    p2.add_argument("--conversion", help="Тип преобразования")
    p2.add_argument("--precision", type=int, default=2,
                    help="Количество знаков после запятой")
    p2.add_argument("--list", action="store_true",
                    help="Показать список преобразований")

    p3 = subparsers.add_parser("number", help="Анализ числа (Вариант 3)")
    p3.add_argument("number", help="Анализируемое число")
    p3.add_argument("--prime", action="store_true", help="Проверить на простоту")
    p3.add_argument("--even", action="store_true", help="Проверить чётность")
    p3.add_argument("--square", action="store_true", help="Проверить полный квадрат")
    p3.add_argument("--all", action="store_true", help="Полный анализ")

    p4 = subparsers.add_parser("purchase", help="Расчёт покупки (Вариант 4)")
    p4.add_argument("name", help="Название товара")
    p4.add_argument("price", help="Цена товара")
    p4.add_argument("--quantity", required=True, help="Количество товара")
    p4.add_argument("--discount", help="Скидка в процентах")
    p4.add_argument("--currency", default="RUB", help="Валюта")
    p4.add_argument("--verbose", action="store_true", help="Подробный вывод")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "calc":
        run_calculator_cli(args)
    elif args.command == "convert":
        run_converter_cli(args)
    elif args.command == "number":
        run_number_cli(args)
    elif args.command == "purchase":
        run_purchase_cli(args)
    else:
        interactive_menu()


if __name__ == "__main__":
    main()