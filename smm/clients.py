"""Mijozlar (brendlar) bilan ishlash."""


def mijoz_qosh(db, nomi, telefon, byudjet=0):
    cur = db.execute("INSERT INTO clients(nomi, telefon, byudjet) VALUES(?, ?, ?)",
                     (nomi, telefon, byudjet))
    db.commit()
    return cur.lastrowid


def mijoz_qidir(db, soz):
    # Parametrli so'rov: foydalanuvchi kiritgan qiymat SQL buyrug'i emas, matn sifatida uzatiladi
    sql = "SELECT id, nomi, telefon, byudjet FROM clients WHERE nomi LIKE ?"
    return [dict(r) for r in db.execute(sql, (f"%{soz}%",)).fetchall()]
