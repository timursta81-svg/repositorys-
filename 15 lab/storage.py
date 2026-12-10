"""Сохранение и загрузка склада в JSON."""
import json
import os

from logic import Warehouse


class StorageError(Exception):
    pass


def load(path):
    try:
        with open(path, encoding="utf-8") as file:
            return Warehouse.from_dict(json.load(file))
    except FileNotFoundError:
        return Warehouse()  # первый запуск: пустой склад
    except (OSError, ValueError) as error:
        raise StorageError(f"Не удалось прочитать {path}: {error}") from error


def save(path, warehouse):
    temp = f"{path}.tmp"
    try:
        with open(temp, "w", encoding="utf-8") as file:
            json.dump(warehouse.to_dict(), file, ensure_ascii=False, indent=2)
        os.replace(temp, path)  # старый файл не испортится при сбое записи
    except OSError as error:
        raise StorageError(f"Не удалось сохранить {path}: {error}") from error
