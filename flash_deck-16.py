# === Stage 16: Быстрые фильтры ===
# Project: FlashDeck
from datetime import datetime, timedelta


def parse_date(value):
    if value is None:
        return None
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d.%m.%Y", "%d.%m.%y"):
        try:
            return datetime.strptime(value, fmt)
        except ValueError:
            continue
    return None


def get_today():
    return datetime.now().date()


def is_due_today(card, today=None):
    today = today or get_today()
    return parse_date(card.get("due_date")) == today


def is_this_week(card, today=None):
    today = today or get_today()
    due = parse_date(card.get("due_date"))
    if due is None:
        return False
    start = today - timedelta(days=today.weekday())
    end = start + timedelta(days=6)
    return start <= due <= end


def is_overdue(card, today=None):
    today = today or get_today()
    due = parse_date(card.get("due_date"))
    return due is not None and due < today


def apply_filter(cards, filter_name, today=None):
    if filter_name == "today":
        return [c for c in cards if is_due_today(c, today)]
    if filter_name == "this_week":
        return [c for c in cards if is_this_week(c, today)]
    if filter_name == "overdue":
        return [c for c in cards if is_overdue(c, today)]
    return list(cards)


def get_due_intervals(card, today=None):
    today = today or get_today()
    return {
        "today": is_due_today(card, today),
        "this_week": is_this_week(card, today),
        "overdue": is_overdue(card, today),
    }
