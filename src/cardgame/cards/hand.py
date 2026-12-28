from .card import Card


class Hand:

    # Dunder methods

    def __init__(self) -> None:
        self._cards = []
        self._total = 0
        self._playable = True

    def __str__(self) -> str:
        if not self._cards:
            return "Empty Hand"
        return ", ".join(str(card) for card in self._cards)

    def __repr__(self) -> str:
        return f"Hand(cards = {[card.__repr__() for card in self._cards]!r})"
    
    # Properties

    @property
    def playable(self) -> bool:
        return self._playable

    @property
    def total(self) -> int:
        return self._total

    @property
    def cards(self) -> list[Card]:
        return self._cards
    
    # Other methods

    def add_cards(self, cards: list[Card | None]) -> None:
        for card in cards:
            if isinstance(card, Card):
                self._cards.append(card)
                self.calculate_total()
            elif card is None:
                pass
            else:
                raise ValueError("Unexpected item added to hand class")

    def remove_card(self, index: int = -1) -> Card:
        if not ( len(self._cards) * -1 < index < len(self._cards)):
            raise IndexError(f"Index must be within the hands range: {index}")
        removed_card = self._cards.pop(index)
        self.calculate_total()
        return removed_card

    def clear(self) -> None:
        self._cards.clear()
        self.calculate_total()

    def calculate_total(self) -> None:
        self._total = sum(card.value for card in self._cards)
        aces = sum(card.is_ace for card in self._cards)

        while self._total > 21 and aces > 0:
            self._total -= 10
            aces -= 1

        self._playable = self._total <= 21
