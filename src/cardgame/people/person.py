from cardgame.cards import Card, Hand


class Person:

    # Dunder methods

    def __init__(self, name: str) -> None:
        self._name = name
        self._hand = Hand()

    def __str__(self) -> str:
        return f"{self._name}: {self._hand}"

    def __repr__(self) -> str:
        return f"Person(name = {self._name}, hand = {self._hand.__repr__()})"

    # Properties

    @property
    def name(self) -> str:
        return self._name

    @property
    def hand(self) -> Hand:
        return self._hand

    @property
    def hand_total(self) -> int:
        return self._hand.total

    @property
    def valid_hand(self) -> bool:
        return self._hand.playable

    # Other methods

    def add_cards(self, cards: list[Card]) -> None:
        self._hand.add_cards(cards)
    