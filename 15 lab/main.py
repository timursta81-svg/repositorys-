"""Консольный интерфейс склада."""
import storage

DATA_FILE = "warehouse.json"
MENU = """
1 - Приход
2 - Расход
3 - Остаток товара
4 - Поиск
5 - Все товары
0 - Выход"""


def read_amount():
    try:
        return int(input("Количество: "))
    except ValueError:
        raise ValueError("Количество должно быть целым числом") from None


def show(items):
    if not items:
        print("Ничего не найдено")
    for item in items:
        print(f"{item['name']}: {item['quantity']} шт.")


def handle(choice, warehouse):
    if choice in ("1", "2"):
        name = input("Название: ")
        amount = read_amount()
        action = warehouse.add_stock if choice == "1" else warehouse.remove_stock
        left = action(name, amount)
        storage.save(DATA_FILE, warehouse)
        print(f"Готово. Остаток: {left}")
    elif choice == "3":
        print(f"Остаток: {warehouse.get_quantity(input('Название: '))}")
    elif choice == "4":
        show(warehouse.search(input("Что искать: ")))
    elif choice == "5":
        show(warehouse.list_items())
    else:
        print("Нет такого пункта меню")


def main():
    try:
        warehouse = storage.load(DATA_FILE)
    except storage.StorageError as error:
        print(error)
        return
    try:
        while True:
            print(MENU)
            choice = input("Выбор: ").strip()
            if choice == "0":
                break
            try:
                handle(choice, warehouse)
            except (ValueError, storage.StorageError) as error:
                print(f"Ошибка: {error}")
    except (EOFError, KeyboardInterrupt):
        print("\nВыход")


if __name__ == "__main__":
    main()
