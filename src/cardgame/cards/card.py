

class Card:
    # Holds blackjack values for ranks (and sorting)
    BLACKJACK_VALUES = {
        "2": 2, "3": 3, "4": 4,
        "5": 5, "6": 6, "7": 7,
        "8": 8, "9": 9, "10": 10,
        "jack": 10, "queen": 10,
        "king": 10, "ace": 11}

    SORTING_VALUES = {
        "2": 2, "3": 3, "4": 4,
        "5": 5, "6": 6, "7": 7,
        "8": 8, "9": 9, "10": 10,
        "jack": 11, "queen": 13,
        "king": 13, "ace": 14}

    SUIT_VALUES = {"heart": 0, "spade": 1,
                   "diamond": 2, "club": 3}

    # Dunder methods

    def __init__(self, rank: str, suit: str) -> None:
        self._rank = rank
        self._suit = suit
        self._value = self.BLACKJACK_VALUES[rank]

    def __str__(self) -> str:
        return f"{self._rank.title()} of {self._suit.title()}s"
    
    def __repr__(self) -> str:
        return f"Card(rank = {self._rank}, suit = {self._suit}, value = {self._value})"

    
    def __lt__(self, other: Card) -> bool:
        if not isinstance(other, Card):
            raise NotImplementedError("Card object must be compared with other card object")

        if self._value == other._value:
            return self.SUIT_VALUES[self._suit] < self.SUIT_VALUES[other.suit]
        return self.SORTING_VALUES[self._rank] < self.SORTING_VALUES[other.rank]
    
    # Retrieve methods

    @property # Decorator to make it read only
    def value(self) -> int:
        return self._value

    @property
    def is_ace(self) -> bool:
        return self._rank == "ace"
    
    @property
    def rank(self) -> str:
        return self._rank
    
    @property
    def suit(self) -> str:
        return self._suit
