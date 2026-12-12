from decimal import Decimal
from sqlalchemy import update
from sqlalchemy.exc import IntegrityError
from db import SessionLocal
from models import User, Product

def get_balance(user_id):
    with SessionLocal() as s:
        return s.get(User, user_id).balance

before = get_balance(1)
print("баланс до:", before)

try:
    with SessionLocal.begin() as s:
        # списываем больше, чем есть, без проверки в коде
        s.execute(
            update(User)
            .where(User.id == 1)
            .values(balance= User.balance - Decimal('1000.00'))          
        )
    print("ОШИБКА: база разрешила отрицательный баланс")
except IntegrityError as e:
    print("база отклонила операцию:")
    print(e.orig)                          # текст отказа от PostgreSQL

def get_stock(product_id):
    with SessionLocal() as s:
        return s.get(Product, product_id).stock

stock_before = get_stock(1)
print("склад до:", stock_before)

try:
    with SessionLocal.begin() as s:
        # списываем больше, чем есть на складе, без проверки в коде
        s.execute(
            update(Product)
            .where(Product.id == 1)
            .values(stock=Product.stock - 1000)
        )
    print("ОШИБКА: база разрешила отрицательный склад")
except IntegrityError as e:
    print("база отклонила операцию:")
    print(e.orig)

print("склад после:", get_stock(1))

print("баланс после:", get_balance(1))