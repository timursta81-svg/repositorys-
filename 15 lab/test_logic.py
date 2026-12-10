import os
import tempfile
import unittest

import storage
from logic import Warehouse


class WarehouseTest(unittest.TestCase):
    def setUp(self):
        self.warehouse = Warehouse()
        self.warehouse.add_stock("Ручка", 10)

    def test_add_same_product(self):
        self.assertEqual(self.warehouse.add_stock("ручка", 5), 15)

    def test_remove_all(self):  # граничный случай
        self.assertEqual(self.warehouse.remove_stock("Ручка", 10), 0)

    def test_remove_too_much(self):  # ошибка, остаток не меняется
        with self.assertRaises(ValueError):
            self.warehouse.remove_stock("Ручка", 11)
        self.assertEqual(self.warehouse.get_quantity("Ручка"), 10)

    def test_invalid_amount(self):
        for amount in (0, -1, 2.5, "3", True):
            with self.subTest(amount=amount), self.assertRaises(ValueError):
                self.warehouse.add_stock("Ручка", amount)

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            self.warehouse.add_stock("   ", 1)

    def test_search(self):
        self.assertEqual(self.warehouse.search("РУЧ")[0]["name"], "Ручка")
        self.assertEqual(self.warehouse.search("стол"), [])


class StorageTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = os.path.join(folder.name, "data.json")

    def test_missing_file(self):
        self.assertEqual(storage.load(self.path).list_items(), [])

    def test_save_and_load(self):
        warehouse = Warehouse()
        warehouse.add_stock("Тетрадь", 3)
        storage.save(self.path, warehouse)
        self.assertEqual(storage.load(self.path).get_quantity("Тетрадь"), 3)

    def test_broken_file(self):
        with open(self.path, "w", encoding="utf-8") as file:
            file.write("{oops")
        with self.assertRaises(storage.StorageError):
            storage.load(self.path)


if __name__ == "__main__":
    unittest.main()
