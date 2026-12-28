import sqlite3
from pathlib import Path


DB_PATH = Path(__file__).parent / "inventory.db"


def initialize_database():

    with sqlite3.connect(DB_PATH) as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS inventory_updates (
                product_id TEXT PRIMARY KEY,
                product_name TEXT NOT NULL,
                shelf_stock INTEGER NOT NULL
                    CHECK (shelf_stock >= 0),
                reserve_stock INTEGER
                    CHECK (reserve_stock >= 0),
                demand TEXT NOT NULL DEFAULT 'Medium'
                    CHECK (demand IN ('High', 'Medium', 'Low')),
                expiry_date TEXT,
                return_allowed INTEGER DEFAULT 0
                    CHECK (return_allowed IN (0, 1)),
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_product(
    product_id,
    product_name,
    shelf_stock,
    reserve_stock,
    demand,
    expiry_date=None,
    return_allowed=False
):

    if shelf_stock < 0:
        raise ValueError("Shelf stock cannot be negative.")

    if reserve_stock is not None and reserve_stock < 0:
        raise ValueError("Reserve stock cannot be negative.")

    if demand not in ["High", "Medium", "Low"]:
        raise ValueError("Invalid demand level.")

    if expiry_date:
        expiry_date = str(expiry_date)

    with sqlite3.connect(DB_PATH) as connection:

        connection.execute("""
            INSERT INTO inventory_updates (
                product_id,
                product_name,
                shelf_stock,
                reserve_stock,
                demand,
                expiry_date,
                return_allowed
            )

            VALUES (?, ?, ?, ?, ?, ?, ?)

            ON CONFLICT(product_id)
            DO UPDATE SET
                product_name = excluded.product_name,
                shelf_stock = excluded.shelf_stock,
                reserve_stock = excluded.reserve_stock,
                demand = excluded.demand,
                expiry_date = excluded.expiry_date,
                return_allowed = excluded.return_allowed,
                updated_at = CURRENT_TIMESTAMP

        """, (
            product_id,
            product_name,
            int(shelf_stock),
            int(reserve_stock)
            if reserve_stock is not None else None,
            demand,
            expiry_date,
            int(return_allowed)
        ))


def get_saved_products():

    with sqlite3.connect(DB_PATH) as connection:

        connection.row_factory = sqlite3.Row

        rows = connection.execute("""
            SELECT *
            FROM inventory_updates
        """).fetchall()

    products = {}

    for row in rows:

        products[row["product_id"]] = {
            "product_name": row["product_name"],
            "shelf_stock": row["shelf_stock"],
            "reserve_stock": row["reserve_stock"],
            "demand": row["demand"],
            "expiry_date": row["expiry_date"],
            "return_allowed": bool(row["return_allowed"]),
            "updated_at": row["updated_at"]
        }

    return products


if __name__ == "__main__":

    initialize_database()

    print("Database initialized successfully.")