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
