from playwright.sync_api import (
    sync_playwright,
    TimeoutError as PlaywrightTimeoutError,
    Error as PlaywrightError
)

from urllib.parse import quote
from bot_logic import extract_product_link


browser_path = r"C:\Program Files\Yandex\YandexBrowser\Application\browser.exe"


def search_products(product_name):
    """Ищет товар на ВкусВилле через поисковую систему Яндекс."""

    query = f"{product_name} site:vkusvill.ru"
    search_url = "https://yandex.ru/search/?text=" + quote(query)

    with sync_playwright() as p:
        context = None

        try:
            context = p.chromium.launch_persistent_context(
                user_data_dir=r"yandex_bot_profile",
                executable_path=browser_path,
                headless=False
            )

            page = context.pages[0] if context.pages else context.new_page()

            page.goto(
                search_url,
                wait_until="domcontentloaded",
                timeout=60000
            )

            # Ждём загрузки результатов поиска
            page.wait_for_timeout(3000)

            links = page.locator(
                'a[href*="vkusvill.ru"]'
            ).evaluate_all(
                "(elements) => elements.map(a => ({"
                "title: a.innerText,"
                "url: a.href"
                "}))"
            )

            result = extract_product_link(links)

            if result:
                print("Найден товар:", result)
                return result

            print("Подходящие ссылки не найдены.")
            return None

        except PlaywrightTimeoutError:
            print("Ошибка: превышено время ожидания ответа от сайта.")
            return None

        except PlaywrightError as error:
            print(f"Ошибка соединения или работы браузера: {error}")
            return None

        except Exception as error:
            print(f"Непредвиденная ошибка: {error}")
            return None

        finally:
            if context:
                context.close()


if __name__ == "__main__":
    product = input("Введите название товара: ")
    result = search_products(product)

    if result:
        print("\nСсылка для отправки пользователю:", result)