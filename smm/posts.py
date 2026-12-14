"""Postlarni tekshirish va rejalashtirish."""
from datetime import datetime

from .config import MAX_HESHTEG, PLATFORM_LIMITLARI


def post_tekshir(platforma, matn):
    """Post matnini tekshiradi. To'g'ri bo'lsa "OK", aks holda xato matni."""
    if platforma not in PLATFORM_LIMITLARI:
        return "Noma'lum platforma"
    if len(matn.strip()) == 0:
        return "Post matni bo'sh bo'lmasligi kerak"
    limit = PLATFORM_LIMITLARI[platforma]
    if len(matn) > limit:
        return f"Matn {limit} belgidan oshmasligi kerak"
    if matn.count("#") > MAX_HESHTEG:
        return f"Heshteglar soni {MAX_HESHTEG} tadan oshmasligi kerak"
    return "OK"


def post_rejalashtir(db, client_id, platforma, matn, vaqt, hozir=None):
    xato = post_tekshir(platforma, matn)
    if xato != "OK":
        raise ValueError(xato)
    hozir = hozir or datetime.now()
    if vaqt <= hozir:
        raise ValueError("Rejalashtirish vaqti kelajakda bo'lishi kerak")
    cur = db.execute(
        "INSERT INTO posts(client_id, platforma, matn, vaqt) VALUES(?, ?, ?, ?)",
        (client_id, platforma, matn, vaqt.isoformat()))
    db.commit()
    return cur.lastrowid
