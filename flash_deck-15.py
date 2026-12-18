# === Stage 15: Постраничный вывод ===
# Project: FlashDeck
from typing import Any


def build_page_params(page: int = 1, page_size: int = 10) -> dict[str, Any]:
    """
    Нормализует параметры пагинации: номер страницы и её размер.
    Возвращает словарь с исправленными значениями.
    """
    if page_size is None or page_size <= 0:
        page_size = 10
    if page is None or page < 1:
        page = 1
    return {"page": page, "page_size": page_size}


def paginate(items: list[Any], page: int = 1, page_size: int = 10) -> dict[str, Any]:
    """
    Разбивает список карточек на страницы.
    Возвращает словарь с текущей страницей и метаданными.
    """
    params = build_page_params(page, page_size)
    total = len(items)
    total_pages = (total + params["page_size"] - 1) // params["page_size"]
    if total_pages < 1:
        total_pages = 1
    start = (params["page"] - 1) * params["page_size"]
    end = start + params["page_size"]
    if start > total:
        start = total
    if end > total:
        end = total
    return {
        "page": params["page"],
        "page_size": params["page_size"],
        "total": total,
        "total_pages": total_pages,
        "has_prev": params["page"] > 1,
        "has_next": params["page"] < total_pages,
        "items": items[start:end],
    }
