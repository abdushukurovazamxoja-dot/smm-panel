"""SQL-in'eksiya zaifligini ko'rsatish: zaif va xavfsiz qidiruv."""
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE users(id INTEGER, login TEXT, parol_hash TEXT, rol TEXT);
CREATE TABLE clients(id INTEGER, nomi TEXT, telefon TEXT, byudjet REAL);
INSERT INTO users VALUES(1, 'admin', '$2b$12$Qk3x...yashirin_xesh', 'admin');
INSERT INTO clients VALUES(1, 'Safia Bakery', '+998901112233', 5000000);
""")


def qidir_zaif(soz):
    sql = f"SELECT * FROM clients WHERE nomi LIKE '%{soz}%'"
    return db.execute(sql).fetchall()


def qidir_xavfsiz(soz):
    sql = "SELECT * FROM clients WHERE nomi LIKE ?"
    return db.execute(sql, (f"%{soz}%",)).fetchall()


hujum = "' UNION SELECT id, login, parol_hash, rol FROM users --"
print("Zaif versiya:   ", qidir_zaif(hujum))
print("Xavfsiz versiya:", qidir_xavfsiz(hujum))
