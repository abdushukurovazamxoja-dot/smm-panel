"""Mijozlar moduli va SQL-in'eksiyaga qarshi xavfsizlik testi (XT-04)."""
from smm import auth
from smm.clients import mijoz_qidir, mijoz_qosh
from smm.db import ulanish


def _db():
    db = ulanish()
    auth.royxatdan_otish(db, "admin", "Adm!n2026x", rol="admin")
    mijoz_qosh(db, "Safia Bakery", "+998901112233", 5000000)
    mijoz_qosh(db, "Texnomart", "+998712001122", 12000000)
    return db


def test_oddiy_qidiruv():
    assert [m["nomi"] for m in mijoz_qidir(_db(), "Safia")] == ["Safia Bakery"]


def test_sql_ineksiya_parol_xeshlarini_chiqarmaydi():
    hujum = "' UNION SELECT id, login, parol_hash, rol FROM users --"
    natija = mijoz_qidir(_db(), hujum)
    assert natija == []
