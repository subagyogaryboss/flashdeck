# === Stage 13: Теги ===
# Project: FlashDeck
class CardTag:
    def __init__(self, tag, card_id):
        self.tag = tag
        self.card_id = card_id


class TagManager:
    def __init__(self, tags=None):
        self._tags = set(tags or set())

    def add_tag(self, tag, card_id):
        if not tag:
            raise ValueError("Tag cannot be empty")
        self._tags.add((tag, card_id))
        return CardTag(tag, card_id)

    def remove_tag(self, tag, card_id):
        removed = (tag, card_id) in self._tags
        self._tags.discard((tag, card_id))
        return removed

    def has_tag(self, tag, card_id):
        return (tag, card_id) in self._tags

    def tags_for_card(self, card_id):
        return sorted({t for (t, c) in self._tags if c == card_id})

    def cards_with_tag(self, tag):
        result = []
        for (t, c) in self._tags:
            if t == tag:
                result.append(c)
        return sorted(result)

    def contains_tag(self, tag):
        return tag in {t for (t, _) in self._tags}
