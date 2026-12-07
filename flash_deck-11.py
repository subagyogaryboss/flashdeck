# === Stage 11: Текстовый поиск ===
# Project: FlashDeck
import re


def highlight_matches(text, query, *, case_insensitive=True):
    """Подсвечивает вхождения query в text.

    Возвращает строку, где совпадения обёрнуты в теги
    <mark>...</mark>. Регистронезависимость контролируется
    через аргумент case_insensitive.
    """
    if not query:
        return text

    if case_insensitive:
        query = query.lower()
        pattern = re.compile(re.escape(query), re.IGNORECASE)
    else:
        pattern = re.compile(re.escape(query))

    def _wrap(match):
        return f"<mark>{match.group(0)}</mark>"

    return pattern.sub(_wrap, text)


def search_cards(cards, query, *, case_insensitive=True):
    """Ищет карточки по текстовым полям без учёта регистра.

    Карточка считается найденной, если в любом из полей
    вопрос или ответ встречается query. Совпадения
    подсвечиваются в строке вывода.
    """
    results = []

    for card in cards:
        question = card.get("question", "")
        answer = card.get("answer", "")

        if not (question or answer):
            continue

        question_hit = highlight_matches(question, query, case_insensitive=case_insensitive)
        answer_hit = highlight_matches(answer, query, case_insensitive=case_insensitive)

        if question_hit != question or answer_hit != answer:
            results.append({
                "card": card,
                "question": question_hit,
                "answer": answer_hit,
            })

    return results


if __name__ == "__main__":
    sample_cards = [
        {
            "question": "Что такое Python?",
            "answer": "Язык программирования",
            "deck": "Основы",
            "date": "2024-01-01",
        },
        {
            "question": "Как работает повторение?",
            "answer": "Интервалы роста",
            "deck": "Система",
            "date": "2024-01-02",
        },
    ]

    query = "python"
    found = search_cards(sample_cards, query, case_insensitive=True)

    print(f"Найдено совпадений по '{query}': {len(found)}")

    for item in found:
        print("-" * 40)
        print(f"Вопрос: {item['question']}")
        print(f"Ответ:  {item['answer']}")
        print(f"Колода: {item['card'].get('deck', '')}")
