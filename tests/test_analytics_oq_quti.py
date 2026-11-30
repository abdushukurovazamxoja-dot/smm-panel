"""Oq quti testlari: analytics.py funksiyalarining har bir tarmog'i tekshiriladi."""
import pytest

from smm.analytics import engagement_rate, er_baholash, kampaniya_hisoboti


def test_er_hisoblash():                        # asosiy yo'l
    assert engagement_rate(300, 40, 10, 50, 10000) == 4.0


def test_er_qamrov_nol():                       # 1-if: qamrov <= 0
    with pytest.raises(ValueError):
        engagement_rate(1, 1, 1, 1, 0)


def test_er_manfiy_qiymat():                    # 2-if: manfiy ko'rsatkich
    with pytest.raises(ValueError):
        engagement_rate(-5, 1, 1, 1, 100)


def test_baho_past():                           # if: er < 1.0
    assert er_baholash(0.5) == "past"


def test_baho_ortacha():                        # elif: 1.0 <= er < 3.5
    assert er_baholash(1.0) == "o'rtacha"


def test_baho_yuqori():                         # else: er >= 3.5
    assert er_baholash(3.5) == "yuqori"


def test_hisobot_bosh_royxat():                 # if not postlar
    assert kampaniya_hisoboti([])["postlar_soni"] == 0


def test_hisobot_eng_yaxshi_post():             # asosiy yo'l
    postlar = [
        {"id": 1, "layk": 100, "izoh": 5, "ulashish": 2, "saqlash": 3, "qamrov": 10000},
        {"id": 2, "layk": 400, "izoh": 30, "ulashish": 20, "saqlash": 50, "qamrov": 10000},
    ]
    h = kampaniya_hisoboti(postlar)
    assert h["eng_yaxshi_post"] == 2 and h["ortacha_er"] == 3.05 and h["baho"] == "o'rtacha"
