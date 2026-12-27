from cardgame.cards import Card, Hand


class Person:
    def __init__(self, name: str):
        self._name = name
        self._hand = Hand()

    # Other methods

    def add_cards(self, cards: list[Card]):
        self._hand.add_cards(cards)

    