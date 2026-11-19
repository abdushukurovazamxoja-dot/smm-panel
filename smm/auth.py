"""Autentifikatsiya: ro'yxatdan o'tish va tizimga kirish."""
import time

import bcrypt

MAX_URINISH = 5            # ketma-ket noto'g'ri urinishlar soni
BLOK_SONIYA = 15 * 60      # bloklash muddati: 15 daqiqa


class AuthXato(Exception):
    pass


def royxatdan_otish(db, login, parol):
    if len(parol) < 8:
        raise AuthXato("Parol kamida 8 belgidan iborat bo'lishi kerak")
    xesh = bcrypt.hashpw(parol.encode(), bcrypt.gensalt()).decode()
    db.execute("INSERT INTO users(login, parol_hash) VALUES(?, ?)", (login, xesh))
    db.commit()


def kirish(db, login, parol, hozir=None):
    hozir = time.time() if hozir is None else hozir
    u = db.execute("SELECT * FROM users WHERE login=?", (login,)).fetchone()
    if u is None:
        return False
    if u["bloklangan_gacha"] and hozir < u["bloklangan_gacha"]:
        return False
    if bcrypt.checkpw(parol.encode(), u["parol_hash"].encode()):
        db.execute("UPDATE users SET xato_urinishlar=0, bloklangan_gacha=NULL "
                   "WHERE id=?", (u["id"],))
        db.commit()
        return True
    urinish = u["xato_urinishlar"] + 1
    if urinish >= MAX_URINISH:
        db.execute("UPDATE users SET xato_urinishlar=0, bloklangan_gacha=? "
                   "WHERE id=?", (hozir + BLOK_SONIYA, u["id"]))
    else:
        db.execute("UPDATE users SET xato_urinishlar=? WHERE id=?",
                   (urinish, u["id"]))
    db.commit()
    return False
