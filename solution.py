def is_even(number):
    """Возвращает True, если целое число четное, иначе False."""
    if not isinstance(number, int) or isinstance(number, bool):
        raise ValueError("Введите целое число")

    return number % 2 == 0


def count_even(numbers):
    """Подсчитывает количество четных чисел в списке."""
    return sum(1 for number in numbers if is_even(number))
