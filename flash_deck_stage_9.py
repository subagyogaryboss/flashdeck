# === Stage 9: Фильтрация записей ===
# Project: FlashDeck
def filter_cards(cards, answer=None, start_date=None, end_date=None):
    """Фильтрует карточки по значению поля «ответ» и по диапазону дат.

    params:
        cards: список карточек (словарей или объектов).
        answer: точное совпадение по полю «ответ» (None — не фильтровать).
        start_date: начало диапазона дат (None — без нижней границы).
        end_date: конец диапазона дат (None — без верхней границы).

    returns:
        новый список карточек, прошедших все заданные фильтры.
    """
    result = []
    for card in cards:
        if answer is not None and card.get("answer") != answer:
            continue
        if start_date is not None:
            card_date = card.get("date")
            if card_date is None or card_date < start_date:
                continue
        if end_date is not None:
            card_date = card.get("date")
            if card_date is None or card_date > end_date:
                continue
        result.append(card)
    return result


def filter_cards_by_answer(cards, answer):
    """Возвращает карточки, у которых поле «ответ» равно переданному значению."""
    return [card for card in cards if card.get("answer") == answer]


def filter_cards_by_date_range(cards, start_date=None, end_date=None):
    """Возвращает карточки с датой в заданном диапазоне (включительно)."""
    filtered = []
    for card in cards:
        card_date = card.get("date")
        if card_date is None:
            continue
        if start_date is not None and card_date < start_date:
            continue
        if end_date is not None and card_date > end_date:
            continue
        filtered.append(card)
    return filtered


def find_cards_by_answer_regex(cards, pattern):
    """Возвращает карточки, у которых «ответ» содержит подстроку (регистронезависимо)."""
    import re

    regex = re.compile(re.escape(pattern), re.IGNORECASE)
    return [card for card in cards if regex.search(card.get("answer", ""))]


def search_cards(cards, keyword):
    """Возвращает карточки, у которых вопрос или ответ содержат ключевое слово."""
    import re

    regex = re.compile(re.escape(keyword), re.IGNORECASE)
    return [
        card
        for card in cards
        if regex.search(card.get("question", "")) or regex.search(card.get("answer", ""))
    ]
