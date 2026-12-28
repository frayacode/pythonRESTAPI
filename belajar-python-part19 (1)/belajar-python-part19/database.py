# database.py
import sqlite3
from flask import g

DATABASE = "barang.db"


def get_db():
    """Mengembalikan koneksi database untuk request yang sedang berjalan."""
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(e=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Membuat tabel produk jika belum ada."""
    db = get_db()
    db.execute("""
        CREATE TABLE IF NOT EXISTS produk (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            harga REAL NOT NULL,
            stok INTEGER NOT NULL
        )
    """)
    db.commit()
