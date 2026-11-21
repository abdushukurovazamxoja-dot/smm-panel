"""Ma'lumotlar bazasi (SQLite) bilan ishlash."""
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    login TEXT UNIQUE NOT NULL,
    parol_hash TEXT NOT NULL,
    rol TEXT NOT NULL DEFAULT 'menejer',
    xato_urinishlar INTEGER NOT NULL DEFAULT 0,
    bloklangan_gacha REAL
);
CREATE TABLE IF NOT EXISTS clients(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nomi TEXT NOT NULL,
    telefon TEXT,
    byudjet REAL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS posts(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    client_id INTEGER REFERENCES clients(id),
    platforma TEXT NOT NULL,
    matn TEXT NOT NULL,
    vaqt TEXT NOT NULL,
    holat TEXT NOT NULL DEFAULT 'rejalashtirilgan'
);
CREATE TABLE IF NOT EXISTS audit_log(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    vaqt TEXT NOT NULL,
    user_login TEXT,
    amal TEXT NOT NULL
);
"""


def ulanish(yol=":memory:"):
    """Bazaga ulanadi va jadvallarni yaratadi."""
    db = sqlite3.connect(yol)
    db.row_factory = sqlite3.Row
    db.executescript(SCHEMA)
    return db
