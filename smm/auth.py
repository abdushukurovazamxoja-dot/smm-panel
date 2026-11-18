"""Autentifikatsiya: ro'yxatdan o'tish va tizimga kirish."""
import bcrypt


class AuthXato(Exception):
    pass


def royxatdan_otish(db, login, parol):
    if len(parol) < 8:
        raise AuthXato("Parol kamida 8 belgidan iborat bo'lishi kerak")
    xesh = bcrypt.hashpw(parol.encode(), bcrypt.gensalt()).decode()
    db.execute("INSERT INTO users(login, parol_hash) VALUES(?, ?)", (login, xesh))
    db.commit()


def kirish(db, login, parol):
    u = db.execute("SELECT * FROM users WHERE login=?", (login,)).fetchone()
    if u is None:
        return False
    return bcrypt.checkpw(parol.encode(), u["parol_hash"].encode())
