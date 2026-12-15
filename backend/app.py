
import os
import time
import psycopg2
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "ecommerce")
DB_USER = os.getenv("DB_USER", "ecommerce_user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "demo_password123")
DB_PORT = os.getenv("DB_PORT", "5432")


def get_connection():
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT
    )


def initialize_database():
    for attempt in range(30):
        try:
            conn = get_connection()
            cur = conn.cursor()

            cur.execute("""
                CREATE TABLE IF NOT EXISTS products (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    description TEXT,
                    price DECIMAL(10,2) NOT NULL
                )
            """)

            cur.execute("""
                INSERT INTO products (name, description, price)
                SELECT 'Laptop', 'High performance laptop', 55000
                WHERE NOT EXISTS (
                    SELECT 1 FROM products WHERE name = 'Laptop'
                )
            """)

            cur.execute("""
                INSERT INTO products (name, description, price)
                SELECT 'Headphones', 'Wireless headphones', 2500
                WHERE NOT EXISTS (
                    SELECT 1 FROM products WHERE name = 'Headphones'
                )
            """)

            cur.execute("""
                INSERT INTO products (name, description, price)
                SELECT 'Keyboard', 'Mechanical keyboard', 1800
                WHERE NOT EXISTS (
                    SELECT 1 FROM products WHERE name = 'Keyboard'
                )
            """)

            conn.commit()
            cur.close()
            conn.close()
            print("Database initialized successfully")
            return

        except psycopg2.OperationalError:
            print(f"Waiting for PostgreSQL... attempt {attempt + 1}")
            time.sleep(2)

    raise RuntimeError("Could not connect to PostgreSQL")


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/api/products")
def products():
    try:
        conn = get_connection()
        cur = conn.cursor()

        cur.execute(
            "SELECT id, name, description, price FROM products ORDER BY id"
        )

        rows = cur.fetchall()
        result = [
            {
                "id": row[0],
                "name": row[1],
                "description": row[2],
                "price": float(row[3])
            }
            for row in rows
        ]

        cur.close()
        conn.close()

        return jsonify(result)

    except Exception as error:
        return jsonify({"error": str(error)}), 500


if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000)
