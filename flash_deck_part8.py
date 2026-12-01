# === Stage 8: Генерация идентификаторов ===
# Project: FlashDeck
import string
import uuid
from typing import Callable

PROJECT_PREFIX = "flashdeck"


class IdentifierCollisionError(ValueError):
    """Исключение, возникающее при коллизии идентификатора."""


def _random_suffix(length: int = 6) -> str:
    alphabet = string.ascii_lowercase + string.digits
    return "".join(string.choice(alphabet) for _ in range(length))


def generate_unique_id(
    namespace: str | None = None,
    prefix: str | None = None,
    *,
    length: int = 6,
    separator: str = "-",
    generator: Callable[[], str] | None = None,
) -> str:
    """Генерирует уникальный идентификатор с префиксом проекта и проверкой коллизий.

    Идентификатор формируется как ``{prefix}{separator}{suffix}``, где ``prefix``
    по умолчанию берётся из проекта. Для проверки уникальности можно передать
    коллекцию уже существующих идентификаторов (или объект с методом ``__contains__``).
    """
    if prefix is None:
        prefix = PROJECT_PREFIX
    prefix = prefix.strip().lower()
    if not prefix:
        raise ValueError("Префикс не может быть пустым")
    if not 1 <= length <= 12:
        raise ValueError("Длина суффикса должна быть от 1 до 12")
    if generator is None:
        generator = _random_suffix

    existing: set[str] | None = None
    if namespace is not None:
        existing = set(namespace)

    while True:
        candidate = f"{prefix}{separator}{generator(length=length)}"
        if existing is not None and candidate in existing:
            continue
        return candidate
