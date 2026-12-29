# === Stage 19: Массовое обновление ===
# Project: FlashDeck
from datetime import datetime

class Card:
    def __init__(self, question, answer, deck, date):
        self.question = question
        self.answer = answer
        self.deck = deck
        self.date = date

class Review:
    def __init__(self, card, interval):
        self.card = card
        self.interval = interval
        self.reviewed_at = None

class Deck:
    def __init__(self, name):
        self.name = name
        self.cards = []
        self.reviews = []

    def add_card(self, card):
        self.cards.append(card)

    def add_review(self, card, interval):
        review = Review(card, interval)
        self.reviews.append(review)
        review.reviewed_at = datetime.now()
        return review

class FlashDeck:
    def __init__(self):
        self.decks = {}

    def get_deck(self, name):
        if name not in self.decks:
            self.decks[name] = Deck(name)
        return self.decks[name]

    def preview_changes(self, predicate, updates):
        deck = None
        affected_cards = []
        for card in deck.cards if deck else []:
            if predicate(card):
                affected_cards.append(card)
        return affected_cards, updates

    def bulk_update(self, predicate, updates):
        deck = None
        for name, d in self.decks.items():
            if predicate is None or predicate(d):
                deck = d
                break
        if deck is None:
            raise ValueError("Колода не найдена")
        for card in deck.cards:
            if predicate(card):
                for key, value in updates.items():
                    setattr(card, key, value)
        return deck
