CREATE_PRODUCTS = """
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        product TEXT NOT NULL,
        completed INTEGER DEFAULT 0
    )
"""

INSERT_PRODUCT = "INSERT INTO products (product) VALUES (?)"

SELECT_PRODUCTS = "SELECT id, product, completed FROM products"

SELECT_PRODUCTS_COMPLETED = "SELECT id, product, completed FROM products WHERE completed = 1"

SELECT_PRODUCTS_UNCOMPLETED = "SELECT id, product, completed FROM products WHERE completed = 0"

DELETE_PRODUCT = "DELETE FROM products WHERE id = ?"
