"""Autentifikatsiya va avtorizatsiya (rollar asosida kirish - RBAC)."""
import time

import bcrypt

from .audit import yoz

MAX_URINISH = 5            # ketma-ket noto'g'ri urinishlar soni
BLOK_SONIYA = 15 * 60      # bloklash muddati: 15 daqiqa
ROLLAR = ("admin", "menejer", "mijoz")

RUXSATLAR = {
    "admin":   {"mijoz_qoshish", "post_yaratish", "hisobot_korish", "foydalanuvchi_boshqarish"},
    "menejer": {"mijoz_qoshish", "post_yaratish", "hisobot_korish"},
    "mijoz":   {"hisobot_korish"},
}


class AuthXato(Exception):
    pass


def royxatdan_otish(db, login, parol, rol="menejer"):
    if rol not in ROLLAR:
        raise AuthXato("Noma'lum rol")
    if len(parol) < 8:
        raise AuthXato("Parol kamida 8 belgidan iborat bo'lishi kerak")
    xesh = bcrypt.hashpw(parol.encode(), bcrypt.gensalt()).decode()
    db.execute("INSERT INTO users(login, parol_hash, rol) VALUES(?, ?, ?)",
               (login, xesh, rol))
    db.commit()
    yoz(db, login, "ro'yxatdan o'tdi")


def kirish(db, login, parol, hozir=None):
    hozir = time.time() if hozir is None else hozir
    u = db.execute("SELECT * FROM users WHERE login=?", (login,)).fetchone()
    if u is None:
        return False
    if u["bloklangan_gacha"] and hozir < u["bloklangan_gacha"]:
        yoz(db, login, "bloklangan hisobga kirish urinishi")
        return False
    if bcrypt.checkpw(parol.encode(), u["parol_hash"].encode()):
        db.execute("UPDATE users SET xato_urinishlar=0, bloklangan_gacha=NULL "
                   "WHERE id=?", (u["id"],))
        db.commit()
        yoz(db, login, "tizimga kirdi")
        return True
    urinish = u["xato_urinishlar"] + 1
    if urinish >= MAX_URINISH:
        db.execute("UPDATE users SET xato_urinishlar=0, bloklangan_gacha=? "
                   "WHERE id=?", (hozir + BLOK_SONIYA, u["id"]))
        yoz(db, login, "hisob 15 daqiqaga bloklandi")
    else:
        db.execute("UPDATE users SET xato_urinishlar=? WHERE id=?",
                   (urinish, u["id"]))
    db.commit()
    return False


def ruxsat_bormi(rol, amal):
    return amal in RUXSATLAR.get(rol, set())
