import unittest

from bot_logic import parse_products, extract_product_link


class TestBot(unittest.TestCase):

    # Тест 1. Разделение товаров через запятую
    def test_split_by_comma(self):
        result = parse_products("Молоко, Хлеб, Сыр")

        self.assertEqual(
            result,
            ["Молоко", "Хлеб", "Сыр"]
        )

    # Тест 2. Разделение товаров через перенос строки
    def test_split_by_newline(self):
        result = parse_products("Молоко\nХлеб\nСыр")

        self.assertEqual(
            result,
            ["Молоко", "Хлеб", "Сыр"]
        )

    # Тест 3. Удаление пробелов и пустых элементов
    def test_remove_empty_elements(self):
        result = parse_products(" Молоко, , Хлеб,  , Сыр ")

        self.assertEqual(
            result,
            ["Молоко", "Хлеб", "Сыр"]
        )

    # Тест 4. Выбор правильной ссылки на товар
    def test_find_valid_product_link(self):
        links = [
            {
                "title": "Главная страница",
                "url": "https://vkusvill.ru/"
            },
            {
                "title": "Молоко",
                "url": "https://vkusvill.ru/goods/moloko.html?source=search"
            },
            {
                "title": "Другой сайт",
                "url": "https://example.com/goods/moloko"
            }
        ]

        result = extract_product_link(links)

        self.assertEqual(
            result,
            "https://vkusvill.ru/goods/moloko.html"
        )

    # Тест 5. Отсутствие подходящих товаров
    def test_no_product_found(self):
        links = [
            {
                "title": "Главная страница",
                "url": "https://vkusvill.ru/"
            },
            {
                "title": "Другой сайт",
                "url": "https://example.com/goods/moloko"
            }
        ]

        result = extract_product_link(links)

        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()