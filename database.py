
import sqlite3


def get_connection():

    connection = sqlite3.connect("coupons.db")

    return connection


def create_tables():

    connection = get_connection()
    cursor = connection.cursor()

    # COUPONS TABLE
    q1 = """
    CREATE TABLE IF NOT EXISTS coupons(
        coupon_id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        store_name TEXT NOT NULL,
        category TEXT NOT NULL,
        coupon_code TEXT NOT NULL,
        discount TEXT NOT NULL,
        description TEXT,
        store_url TEXT,
        expiry_date TEXT,
        is_verified INTEGER DEFAULT 0,
        copy_count INTEGER DEFAULT 0,
        usage_count INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """

    # STORES TABLE
    q2 = """
    CREATE TABLE IF NOT EXISTS stores(
        store_id INTEGER PRIMARY KEY AUTOINCREMENT,
        store_name TEXT NOT NULL UNIQUE,
        store_url TEXT
    )
    """

    # CATEGORIES TABLE
    q3 = """
    CREATE TABLE IF NOT EXISTS categories(
        category_id INTEGER PRIMARY KEY AUTOINCREMENT,
        category_name TEXT NOT NULL UNIQUE
    )
    """

    # ACTIVITIES TABLE
    q4 = """
    CREATE TABLE IF NOT EXISTS activities(
        activity_id INTEGER PRIMARY KEY AUTOINCREMENT,
        activity_name TEXT NOT NULL,
        description TEXT,
        activity_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """

    cursor.execute(q1)
    cursor.execute(q2)
    cursor.execute(q3)
    cursor.execute(q4)

    connection.commit()
    connection.close()


create_tables()


def insert_existing_stores_and_categories():

    connection = get_connection()
    cursor = connection.cursor()

    # Get existing stores from coupons table
    q1 = """
    INSERT OR IGNORE INTO stores (store_name, store_url)
    SELECT DISTINCT store_name, store_url
    FROM coupons
    """

    cursor.execute(q1)

    # Get existing categories from coupons table
    q2 = """
    INSERT OR IGNORE INTO categories (category_name)
    SELECT DISTINCT category
    FROM coupons
    """

    cursor.execute(q2)

    connection.commit()
    connection.close()


insert_existing_stores_and_categories()