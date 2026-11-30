"""Postlar samaradorligi tahlili (engagement rate)."""
from .config import ER_PAST, ER_YUQORI


def engagement_rate(layk, izoh, ulashish, saqlash, qamrov):
    """ER = (layk + izoh + ulashish + saqlash) / qamrov * 100%."""
    if qamrov <= 0:
        raise ValueError("Qamrov musbat bo'lishi kerak")
    if min(layk, izoh, ulashish, saqlash) < 0:
        raise ValueError("Ko'rsatkichlar manfiy bo'lishi mumkin emas")
    return round((layk + izoh + ulashish + saqlash) / qamrov * 100, 2)


def er_baholash(er):
    if er < ER_PAST:
        return "past"
    elif er < ER_YUQORI:
        return "o'rtacha"
    else:
        return "yuqori"


def kampaniya_hisoboti(postlar):
    """Postlar ro'yxati bo'yicha o'rtacha ER va eng yaxshi postni topadi."""
    if not postlar:
        return {"postlar_soni": 0, "ortacha_er": 0.0, "eng_yaxshi_post": None}
    natija = [(p["id"], engagement_rate(p["layk"], p["izoh"], p["ulashish"],
                                         p["saqlash"], p["qamrov"])) for p in postlar]
    eng_yaxshi = max(natija, key=lambda x: x[1])
    ortacha = round(sum(er for _, er in natija) / len(natija), 2)
    return {"postlar_soni": len(natija), "ortacha_er": ortacha,
            "eng_yaxshi_post": eng_yaxshi[0], "baho": er_baholash(ortacha)}
