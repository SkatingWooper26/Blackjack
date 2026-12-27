from cardgame.cards import Card, Hand


class Person:

    # Dunder methods

    def __init__(self, name: str) -> None:
        self._name = name
        self._hand = Hand()

    # Properties

    @property
    def name(self) -> str:
        return self._name

    @property
    def hand(self) -> Hand:
        return self._hand

    @property
    def cards(self) -> list[Card]:
        return self._hand.cards

    # Other methods

    def add_cards(self, cards: list[Card]) -> None:
        self._hand.add_cards(cards)
    