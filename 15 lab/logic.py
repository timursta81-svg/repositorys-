"""Логика склада: без input() и print()."""


class Warehouse:
    def __init__(self):
        # ключ: название в нижнем регистре, значение: {"name", "quantity"}
        self._items = {}

    @staticmethod
    def _clean_name(name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Название не может быть пустым")
        return name.strip()

    @staticmethod
    def _check_amount(amount):
        if type(amount) is not int or amount <= 0:
            raise ValueError("Количество должно быть целым числом больше 0")

    def _find(self, name):
        key = self._clean_name(name).casefold()
        if key not in self._items:
            raise ValueError("Товар не найден")
        return self._items[key]

    def add_stock(self, name, amount):
        """Приход товара. Возвращает новый остаток."""
        name = self._clean_name(name)
        self._check_amount(amount)
        item = self._items.setdefault(name.casefold(), {"name": name, "quantity": 0})
        item["quantity"] += amount
        return item["quantity"]

    def remove_stock(self, name, amount):
        """Расход товара. Остаток не может стать отрицательным."""
        item = self._find(name)
        self._check_amount(amount)
        if amount > item["quantity"]:
            raise ValueError(f"Недостаточно товара, остаток: {item['quantity']}")
        item["quantity"] -= amount
        return item["quantity"]

    def get_quantity(self, name):
        return self._find(name)["quantity"]

    def search(self, query):
        """Поиск по части названия без учёта регистра."""
        query = self._clean_name(query).casefold()
        return [item for item in self.list_items() if query in item["name"].casefold()]

    def list_items(self):
        return [dict(self._items[key]) for key in sorted(self._items)]

    def to_dict(self):
        return {"items": self.list_items()}

    @classmethod
    def from_dict(cls, data):
        """Создаёт склад из данных JSON и проверяет их."""
        if not isinstance(data, dict) or not isinstance(data.get("items"), list):
            raise ValueError("Неверная структура данных")
        warehouse = cls()
        for item in data["items"]:
            if not isinstance(item, dict):
                raise ValueError("Неверная запись о товаре")
            name = cls._clean_name(item.get("name"))
            quantity = item.get("quantity")
            if type(quantity) is not int or quantity < 0:
                raise ValueError("Неверный остаток")
            if name.casefold() in warehouse._items:
                raise ValueError("Повторяющийся товар")
            warehouse._items[name.casefold()] = {"name": name, "quantity": quantity}
        return warehouse
