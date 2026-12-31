# === Stage 20: Статусы записей ===
# Project: FlashDeck
"""Модуль жизненного цикла карточек FlashDeck: статусы и допустимые переходы.

Содержит определения статусов карточки и таблицу допустимых переходов между
ними. Модуль самодостаточен и не ссылается на остальной код проекта.
"""

# Статусы жизненного цикла карточки.
STATUS_DRAFT = "draft"
STATUS_DUE = "due"
STATUS_LEARNING = "learning"
STATUS_REPEATING = "repeating"
STATUS_MASTERED = "mastered"
STATUS_ARCHIVED = "archived"

# Порядок следования статусов в жизненном цикле карточки.
LIFECYCLE_ORDER = (
    STATUS_DRAFT,
    STATUS_DUE,
    STATUS_LEARNING,
    STATUS_REPEATING,
    STATUS_MASTERED,
    STATUS_ARCHIVED,
)

# Таблица допустимых переходов между статусами карточки.
# Ключ — текущий статус, значение — множество допустимых следующих статусов.
ALLOWED_TRANSITIONS = {
    STATUS_DRAFT: {STATUS_DUE},
    STATUS_DUE: {STATUS_LEARNING, STATUS_ARCHIVED},
    STATUS_LEARNING: {STATUS_REPEATING, STATUS_ARCHIVED},
    STATUS_REPEATING: {STATUS_REPEATING, STATUS_MASTERED, STATUS_ARCHIVED},
    STATUS_MASTERED: {STATUS_MASTERED, STATUS_ARCHIVED},
    STATUS_ARCHIVED: set(),
}


def is_valid_transition(current_status, next_status):
    """Проверка допустимости перехода между статусами карточки.

    Возвращает True, если переход из current_status в next_status допустим,
    иначе False.
    """
    if current_status not in ALLOWED_TRANSITIONS:
        return False
    return next_status in ALLOWED_TRANSITIONS[current_status]


def next_possible_statuses(current_status):
    """Список допустимых следующих статусов для текущего статуса карточки."""
    return sorted(ALLOWED_TRANSITIONS.get(current_status, set()),
                  key=LIFECYCLE_ORDER.index)


def is_terminal_status(status):
    """Проверка, является ли статус конечным (без исходящих переходов)."""
    return not ALLOWED_TRANSITIONS.get(status, set())


def get_status_order_index(status):
    """Индекс статуса в порядке жизненного цикла; для неизвестных — большой число."""
    try:
        return LIFECYCLE_ORDER.index(status)
    except ValueError:
        return len(LIFECYCLE_ORDER)


def get_valid_statuses_between(start_status, end_status):
    """Список статусов, лежащих между start_status и end_status в цикле."""
    if start_status not in LIFECYCLE_ORDER or end_status not in LIFECYCLE_ORDER:
        return []
    start_index = LIFECYCLE_ORDER.index(start_status)
    end_index = LIFECYCLE_ORDER.index(end_status)
    if end_index < start_index:
        start_index, end_index = end_index, start_index
    return LIFECYCLE_ORDER[start_index:end_index + 1]
