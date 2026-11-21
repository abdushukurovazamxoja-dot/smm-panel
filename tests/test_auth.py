"""Autentifikatsiya va xavfsizlik talablari testlari (XT-01, XT-02, XT-05)."""
import pytest

from smm import auth
from smm.db import ulanish


@pytest.fixture
def db():
    d = ulanish()
    auth.royxatdan_otish(d, "aziza", "Smm2026pass", rol="menejer")
    return d


def test_parol_ochiq_saqlanmaydi(db):          # XT-01
    h = db.execute("SELECT parol_hash FROM users WHERE login='aziza'").fetchone()[0]
    assert h != "Smm2026pass" and h.startswith("$2b$")


def test_togri_parol_bilan_kirish(db):
    assert auth.kirish(db, "aziza", "Smm2026pass", hozir=1000)


def test_notogri_parol(db):
    assert not auth.kirish(db, "aziza", "xato-parol", hozir=1000)


def test_mavjud_bolmagan_login(db):
    assert not auth.kirish(db, "yoq", "Smm2026pass", hozir=1000)


def test_5_xatodan_keyin_bloklanadi(db):        # XT-02
    for _ in range(5):
        auth.kirish(db, "aziza", "xato", hozir=1000)
    assert not auth.kirish(db, "aziza", "Smm2026pass", hozir=1000 + 60)
    assert auth.kirish(db, "aziza", "Smm2026pass", hozir=1000 + 15 * 60 + 1)


def test_qisqa_parol_rad_etiladi():
    with pytest.raises(auth.AuthXato):
        auth.royxatdan_otish(ulanish(), "ali", "1234567")


def test_nomalum_rol_rad_etiladi():
    with pytest.raises(auth.AuthXato):
        auth.royxatdan_otish(ulanish(), "ali", "Uzunparol1", rol="superadmin")


def test_rbac_mijoz_post_yarata_olmaydi():      # XT-05
    assert not auth.ruxsat_bormi("mijoz", "post_yaratish")
    assert auth.ruxsat_bormi("menejer", "post_yaratish")


def test_audit_jurnaliga_yoziladi(db):
    auth.kirish(db, "aziza", "Smm2026pass", hozir=1000)
    amallar = [r["amal"] for r in db.execute("SELECT amal FROM audit_log")]
    assert "tizimga kirdi" in amallar
