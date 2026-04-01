import os
import pandas as pd
import requests
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")


def load_data():
    df = pd.read_csv("sales.csv")
    return df


def calculate_metrics(df):
    revenue = df["price"].sum()
    orders = len(df)
    avg_check = revenue / orders if orders > 0 else 0

    top_product = df["product"].value_counts().idxmax()
    top_sales = df["product"].value_counts().max()

    return revenue, orders, avg_check, top_product, top_sales


def send_report(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    response = requests.post(
        url,
        data={
            "chat_id": CHAT_ID,
            "text": message
        },
        timeout=15
    )

    print("Статус ответа:", response.status_code)
    print("Ответ Telegram:", response.text)


def main():
    if not BOT_TOKEN or not CHAT_ID:
        raise ValueError("BOT_TOKEN или CHAT_ID не найдены в .env")

    df = load_data()

    revenue, orders, avg_check, top_product, top_sales = calculate_metrics(df)

    message = f"""
📊 Отчёт продаж

💰 Выручка: {revenue} ₽
📦 Заказов: {orders}
🧾 Средний чек: {round(avg_check, 2)} ₽

🏆 Топ товар:
{top_product} — {top_sales} продаж
"""

    send_report(message)


if __name__ == "__main__":
    main()