from playwright.sync_api import sync_playwright

YANDEX_PATH = r"C:\Program Files\Yandex\YandexBrowser\Application\browser.exe"

with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=YANDEX_PATH,
        headless=False
    )

    page = browser.new_page()

    page.on("requestfailed", lambda request: print(
        "ОШИБКА ЗАПРОСА:",
        request.url.split("?")[0],
        request.failure
    ))

    try:
        response = page.goto(
            "https://www.amazon.de/",
            wait_until="domcontentloaded",
            timeout=60000
        )

        print("Статус:", response.status if response else "Нет ответа")
        print("Заголовок:", page.title())
        print("Адрес:", page.url)

    except Exception as error:
        print("Ошибка загрузки:", error)

    input("Нажми Enter для закрытия браузера...")
    browser.close()