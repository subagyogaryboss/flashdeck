# === Stage 17: Поиск дубликатов ===
# Project: FlashDeck
def normalize_value(value):
    if value is None:
        return ""
    return str(value).strip().lower()


def normalize_question(question):
    question = normalize_value(question)
    return " ".join(question.split())


def normalize_answer(answer):
    answer = normalize_value(answer)
    return " ".join(answer.split())


def normalize_deck(deck):
    deck = normalize_value(deck)
    return " ".join(deck.split())


def normalize_date(date):
    date = normalize_value(date)
    return date.split(" ")[0]


def normalize_card(card):
    return (
        normalize_question(card.get("question", ""))
        + "\n"
        + normalize_answer(card.get("answer", ""))
        + "\n"
        + normalize_deck(card.get("deck", ""))
        + "\n"
        + normalize_date(card.get("date", ""))
    )


def normalize_pair(card1, card2):
    return normalize_card(card1) == normalize_card(card2)


def find_duplicates(cards):
    duplicates = []
    for index in range(len(cards)):
        for other_index in range(index + 1, len(cards)):
            if normalize_pair(cards[index], cards[other_index]):
                duplicates.append((index, other_index))
    return duplicates
