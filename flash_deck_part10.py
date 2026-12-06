# === Stage 10: Сортировка записей ===
# Project: FlashDeck
from datetime import datetime


def parse_date(value):
    if value is None:
        return datetime.min
    try:
        return datetime.fromisoformat(value)
    except (ValueError, TypeError):
        return datetime.min


def sort_key(card):
    question = (card.get("question") or "").lower()
    question = question.strip()
    return (question, parse_date(card.get("date")))


def sort_cards(cards, field="question", reverse=False):
    cards = list(cards)
    if field == "question":
        cards.sort(key=sort_key, reverse=reverse)
    elif field == "date":
        cards.sort(key=lambda card: parse_date(card.get("date")), reverse=reverse)
    return cards
