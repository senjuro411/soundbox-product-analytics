"""Генератор учебных (выдуманных) данных магазина SoundBox."""
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)  # при каждом запуске данные одинаковые
END = datetime(2026, 12, 27)
OUT = Path("data")
OUT.mkdir(exist_ok=True)

# Заложенная проблема: с телефона реже кладут товар в корзину
CART_CHANCE = {"phone": 0.38, "computer": 0.68}
BUY_CHANCE = 0.6  # из корзины в покупку

products = [
    (1, "Наушники-вкладыши", 990), (2, "Беспроводные наушники", 3990),
    (3, "Накладные наушники", 6990), (4, "Игровая гарнитура", 4990),
    (5, "Колонка мини", 1990), (6, "Колонка большая", 8990),
    (7, "Чехол для наушников", 490), (8, "Кабель USB-C", 390),
]
users, events, orders, items = [], [], [], []


def add_event(user_id, event_type, product_id, time):
    events.append([user_id, event_type, product_id, time])


def session(user_id, device, time):
    add_event(user_id, "visit", "", time)
    if random.random() > 0.8:  # часть уходит сразу
        return
    product_id, _, price = random.choice(products)
    time += timedelta(minutes=2)
    add_event(user_id, "view_product", product_id, time)
    if random.random() > CART_CHANCE[device]:
        return
    time += timedelta(minutes=3)
    add_event(user_id, "add_to_cart", product_id, time)
    if random.random() > BUY_CHANCE:
        return
    time += timedelta(minutes=5)
    add_event(user_id, "purchase", product_id, time)
    order_id = len(orders) + 1
    orders.append([order_id, user_id, time])
    items.append([order_id, product_id, random.choice([1, 1, 1, 2]), price])


start = datetime(2026, 7, 1)
for user_id in range(1, 5001):
    first = start + timedelta(minutes=random.randrange(175 * 24 * 60))
    source = random.choice(["ads", "search", "social"])
    device = random.choices(["phone", "computer"], weights=[60, 40])[0]
    users.append([user_id, first.date(), source, device])
    session(user_id, device, first)
    # возвраты в следующие месяцы (пригодится для retention)
    for month, chance in enumerate([0.25, 0.15, 0.10, 0.07, 0.05], start=1):
        later = first + timedelta(days=30 * month)
        if later < END and random.random() < chance:
            session(user_id, device, later)


def save(name, header, rows):
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)
    print(f"{name}: {len(rows)} строк")


events.sort(key=lambda e: e[3])
save("users.csv", ["user_id", "registration_date", "source", "device"], users)
save("products.csv", ["product_id", "product_name", "price"], products)
save("events.csv", ["event_id", "user_id", "event_type", "product_id", "event_time"],
     [[i, *e] for i, e in enumerate(events, start=1)])
save("orders.csv", ["order_id", "user_id", "order_time"], orders)
save("order_items.csv", ["order_id", "product_id", "quantity", "price"], items)
