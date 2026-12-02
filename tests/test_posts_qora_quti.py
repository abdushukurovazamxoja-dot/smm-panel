"""Qora quti testlari: Instagram post matni uzunligi (1-2200 belgi) va heshteglar.

Ekvivalent sinflar: [0] noto'g'ri | [1..2200] to'g'ri | [2201..] noto'g'ri
Chegaraviy qiymatlar: 0, 1, 2199, 2200, 2201
"""
from datetime import datetime, timedelta

import pytest

from smm.db import ulanish
from smm.posts import post_rejalashtir, post_tekshir

OK = "OK"


def test_tc01_bosh_matn():                      # 0 belgi - chegara (< 1)
    assert post_tekshir("instagram", "") != OK


def test_tc02_bir_belgi():                      # 1 belgi - chegara (min)
    assert post_tekshir("instagram", "a") == OK


def test_tc03_orta_qiymat():                    # 1000 belgi - to'g'ri sinf
    assert post_tekshir("instagram", "a" * 1000) == OK


def test_tc04_maksdan_bitta_kam():              # 2199 belgi
    assert post_tekshir("instagram", "a" * 2199) == OK


def test_tc05_maksimal_chegara():               # 2200 belgi - chegara (max)
    assert post_tekshir("instagram", "a" * 2200) == OK


def test_tc06_maksdan_bitta_kop():              # 2201 belgi - chegara (> max)
    assert post_tekshir("instagram", "a" * 2201) != OK


def test_tc07_juda_uzun():                      # 5000 belgi - noto'g'ri sinf
    assert post_tekshir("instagram", "a" * 5000) != OK


def test_tc08_faqat_bosh_joylar():              # "   " - mazmunsiz matn
    assert post_tekshir("instagram", "   ") != OK


def test_tc09_30_heshteg():                     # 30 ta heshteg - chegara (max)
    assert post_tekshir("instagram", " ".join(f"#t{i}" for i in range(30))) == OK


def test_tc10_31_heshteg():                     # 31 ta heshteg - chegara (> max)
    assert post_tekshir("instagram", " ".join(f"#t{i}" for i in range(31))) != OK


def test_tc11_nomalum_platforma():
    assert post_tekshir("myspace", "salom") != OK


def test_tc12_otgan_vaqtga_rejalashtirish():
    hozir = datetime(2026, 12, 1, 12, 0)
    with pytest.raises(ValueError):
        post_rejalashtir(ulanish(), 1, "telegram", "Aksiya!", hozir - timedelta(hours=1), hozir)


def test_tc13_kelajakka_rejalashtirish():
    hozir = datetime(2026, 12, 1, 12, 0)
    db = ulanish()
    pid = post_rejalashtir(db, 1, "telegram", "Aksiya!", hozir + timedelta(days=1), hozir)
    assert db.execute("SELECT holat FROM posts WHERE id=?", (pid,)).fetchone()[0] == "rejalashtirilgan"
