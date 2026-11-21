"""Harakatlar jurnali (audit log): kim, qachon, nima qildi."""
from datetime import datetime


def yoz(db, user_login, amal):
    db.execute("INSERT INTO audit_log(vaqt, user_login, amal) VALUES(?, ?, ?)",
               (datetime.now().isoformat(timespec="seconds"), user_login, amal))
    db.commit()
