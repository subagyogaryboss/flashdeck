# === Stage 18: Слияние записей ===
# Project: FlashDeck
from dataclasses import dataclass, field
from datetime import date
from typing import Optional


@dataclass
class Card:
    question: str
    answer: str
    deck: str = "default"
    date: date = field(default_factory=date)


@dataclass
class Review:
    card: Card
    interval: int = 0
    due: date = field(default_factory=date)


@dataclass
class MergeResult:
    question: str
    answer: str
    deck: str
    date: date
    winners: dict


def choose_winner(field_name: str, first: str, second: str) -> str:
    if first is None and second is None:
        return ""
    if first is None:
        return second
    if second is None:
        return first
    if first != second:
        raise ValueError(
            f"Разные значения для поля '{field_name}': "
            f"'{first}' и '{second}'"
        )
    return first


def merge_cards(first: Card, second: Card, winners: Optional[dict] = None) -> MergeResult:
    if winners is None:
        winners = {}
    merged_question = choose_winner("question", first.question, second.question)
    merged_answer = choose_winner("answer", first.answer, second.answer)
    merged_deck = choose_winner("deck", first.deck, second.deck)
    merged_date = choose_winner(
        "date",
        first.date.isoformat() if first.date else None,
        second.date.isoformat() if second.date else None,
    )
    return MergeResult(
        question=merged_question,
        answer=merged_answer,
        deck=merged_deck,
        date=_parse_date(merged_date),
        winners=winners,
    )


def _parse_date(value: str) -> date:
    if not value:
        return date.today()
    return date.fromisoformat(value)


def build_review(result: MergeResult) -> Review:
    card = Card(
        question=result.question,
        answer=result.answer,
        deck=result.deck,
        date=result.date,
    )
    return Review(card=card)
