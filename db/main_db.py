import sqlite3
from db import queries
from config import path_db


def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.CREATE_PRODUCTS)
    print('База данных подключена!')
    conn.commit()
    conn.close()


def add_product(product):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.INSERT_PRODUCT, (product,))
    conn.commit()
    product_id = cursor.lastrowid
    conn.close()
    return product_id


def get_products(filter_type):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if filter_type == 'completed':
        cursor.execute(queries.SELECT_PRODUCTS_COMPLETED)
    elif filter_type == 'uncompleted':
        cursor.execute(queries.SELECT_PRODUCTS_UNCOMPLETED)
    else:
        cursor.execute(queries.SELECT_PRODUCTS)

    products = cursor.fetchall()
    conn.close()
    return products


def update_product(product_id, completed=None):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()

    if completed is not None:
        cursor.execute(
            "UPDATE products SET completed = ? WHERE id = ?",
            (completed, product_id)
        )

    conn.commit()
    conn.close()


def delete_product(product_id):
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.DELETE_PRODUCT, (product_id,))
    conn.commit()
    conn.close()
