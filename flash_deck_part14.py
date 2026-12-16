# === Stage 14: Группировка ===
# Project: FlashDeck
from collections import Counter


def group_by_answer(cards):
    """Группирует карточки по полю «ответ» и подсчитывает их количество в каждой группе.

    Возвращает словарь, где ключ — значение ответа, а значение — список карточек,
    у которых этот ответ. Порядок групп соответствует порядку первого появления
    соответствующего ответа в исходном списке.
    """
    groups = {}
    for card in cards:
        answer = card.get("ответ")
        if answer not in groups:
            groups[answer] = []
        groups[answer].append(card)
    return groups


def count_by_answer(cards):
    """Подсчитывает количество карточек в каждой группе «ответ»."""
    return Counter(card.get("ответ") for card in cards)


def summary_by_answer(cards):
    """Возвращает подсчёт количества карточек по каждому «ответу».

    Ключи — значения ответа, значения — количество карточек с этим ответом.
    Группы с нулевым количеством в исходном списке не учитываются.
    """
    return dict(count_by_answer(cards))
