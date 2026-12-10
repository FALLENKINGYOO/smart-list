import telebot
import os

from dotenv import load_dotenv
from search_products import search_products
from bot_logic import parse_products


# Загружаем токен из env.env
load_dotenv("env.env")

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("Не найден BOT_TOKEN в env.env")


bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def main(message):
    bot.send_message(
        message.chat.id,
        "Здорова! Я ищу товары во ВкусВилле.\n\n"
        "Отправь список товаров через запятую "
        "или каждый товар с новой строки."
    )


@bot.message_handler(content_types=["text"])
def get_products(message):
    text = message.text.strip()

    if not text:
        bot.send_message(
            message.chat.id,
            "Отправь название товара."
        )
        return

    # Разделяем сообщение на отдельные товары
    products = parse_products(text)

    if not products:
        bot.send_message(
            message.chat.id,
            "Не удалось распознать товары. Попробуй ещё раз."
        )
        return

    bot.send_message(
        message.chat.id,
        f"Получил товаров: {len(products)}.\nНачинаю поиск!"
    )

    # Ищем каждый товар отдельно
    for product in products:
        bot.send_message(
            message.chat.id,
            f"🔎 Ищу: {product}"
        )

        result = search_products(product)

        if result:
            bot.send_message(
                message.chat.id,
                f"✅ {product}\n{result}"
            )
        else:
            bot.send_message(
                message.chat.id,
                f"❌ Не удалось найти: {product}"
            )

    bot.send_message(
        message.chat.id,
        "🏁 Поиск всех товаров завершён!"
    )


print("Бот запущен!")
bot.infinity_polling()