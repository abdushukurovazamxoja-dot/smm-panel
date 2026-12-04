"""Mijozlar (brendlar) bilan ishlash."""


def mijoz_qosh(db, nomi, telefon, byudjet=0):
    cur = db.execute("INSERT INTO clients(nomi, telefon, byudjet) VALUES(?, ?, ?)",
                     (nomi, telefon, byudjet))
    db.commit()
    return cur.lastrowid


def mijoz_qidir(db, soz):
    sql = f"SELECT id, nomi, telefon, byudjet FROM clients WHERE nomi LIKE '%{soz}%'"
    return [dict(r) for r in db.execute(sql).fetchall()]
