# === Stage 12: Поиск по нескольким словам ===
# Project: FlashDeck
import re
from datetime import datetime
from typing import List, Dict, Optional, Callable


class Card:
    def __init__(self, question: str, answer: str, deck: str, date: Optional[str] = None):
        self.question = question
        self.answer = answer
        self.deck = deck
        self.date = date or datetime.now().isoformat()


class Review:
    def __init__(self, card: Card, interval: int, due: str):
        self.card = card
        self.interval = interval
        self.due = due


def _tokenize(query: str) -> List[str]:
    tokens = []
    for chunk in re.split(r'\s+', query.strip()):
        if chunk.startswith('-'):
            tokens.append('-' + chunk[1:].strip())
        else:
            tokens.append(chunk.strip())
    return [t for t in tokens if t]


def _escape_regexp(token: str) -> str:
    return re.escape(token)


def _build_pattern(tokens: List[str]) -> str:
    parts = []
    for token in tokens:
        if token.startswith('-'):
            word = token[1:]
            parts.append(r'(?<![\w\-])' + _escape_regexp(word) + r'(?![\w\-])')
        else:
            parts.append(r'(?<![\w\-])' + _escape_regexp(token) + r'(?![\w\-])')
    return '|'.join(parts)


def matches_query(card: Card, query: str) -> bool:
    tokens = _tokenize(query)
    if not tokens:
        return True
    pattern = r'(?:(?:' + _build_pattern(tokens) + r')\s+)+\s*'
    haystack = ' '.join([card.question, card.answer])
    return re.search(pattern, haystack, re.IGNORECASE) is not None


def matches_query_in_deck(cards: List[Card], query: str) -> List[Card]:
    tokens = _tokenize(query)
    if not tokens:
        return list(cards)
    pattern = r'(?:(?:' + _build_pattern(tokens) + r')\s+)+\s*'
    haystack = ' '.join([card.question, card.answer] for card in cards)
    return [card for card in cards if re.search(pattern, haystack, re.IGNORECASE)]


def find_reviews_by_card(cards: List[Card], reviews: List[Review], query: str) -> List[Review]:
    matched = matches_query_in_deck(cards, query)
    return [review for review in reviews if review.card in matched]


def parse_query(query: str) -> Dict[str, List[str]]:
    tokens = _tokenize(query)
    includes = [t for t in tokens if not t.startswith('-')]
    excludes = [t[1:] for t in tokens if t.startswith('-')]
    return {'includes': includes, 'excludes': excludes}


def matches_query_advanced(card: Card, query: str) -> bool:
    parsed = parse_query(query)
    if not parsed['includes'] and not parsed['excludes']:
        return True
    haystack = ' '.join([card.question, card.answer])
    include_pattern = r'(?:(?:' + _build_pattern(parsed['includes']) + r')\s+)+\s*'
    exclude_pattern = r'(?:(?:' + _build_pattern(parsed['excludes']) + r')\s+)+\s*'
    if parsed['includes'] and re.search(include_pattern, haystack, re.IGNORECASE) is None:
        return False
    if parsed['excludes']:
        for excluded in parsed['excludes']:
            if re.search(_escape_regexp(excluded), haystack, re.IGNORECASE):
                return False
    return True


def summarize_deck(cards: List[Card]) -> Dict[str, int]:
    by_deck: Dict[str, int] = {}
    for card in cards:
        by_deck[card.deck] = by_deck.get(card.deck, 0) + 1
    return by_deck


def due_reviews(cards: List[Card], reviews: List[Review], today: str) -> List[Review]:
    today_date = datetime.fromisoformat(today)
    due = []
    for review in reviews:
        due_date = datetime.fromisoformat(review.due)
        if due_date <= today_date:
            due.append(review)
    return due


def card_stats(cards: List[Card]) -> Dict[str, str]:
    total = len(cards)
    decks = summarize_deck(cards)
    return {
        'total': total,
        'decks': decks,
        'generated': datetime.now().isoformat()
    }
