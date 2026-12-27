import random


# Basic card class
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
    
    # Other Methods

    def change_ace_value(self): # Changes ace value for specific card
        if self._rank != "ace": # Checks the card is an Ace
            raise ValueError("You can only change the ace value of an ace")

        if self._value == 11:
            self._value = 1


class Deck:
    RANKS: tuple = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "jack", "queen", "king", "ace")
    SUITS: tuple = ("heart", "spade", "diamond", "club")
    
    def __init__(self) -> None:
        self._cards: list = []
        self.reset()
    
    # Dunder methods

    def __str__(self) -> str:
        return f"Deck with {len(self._cards)} cards remaining"
    
    def __repr__(self) -> str:
        return f"Deck(cards={self._cards!r})"
    
    def __len__(self) -> int:
        return len(self._cards)

    # Other Methods

    def shuffle(self) -> None:
        random.shuffle(self._cards)

    def sort(self) -> None:
        self._cards.sort()

    def draw(self, amount: int = 1) -> list[Card]:
        if amount <= 0 :
            raise ValueError("Cannot draw a negative amount of cards from the deck")
        if amount > len(self._cards):
            raise ValueError("Cannot draw more cards then there are in deck")
        return [self._cards.pop() for _ in range(amount)]

    def reset(self) -> None:
        self._cards: list = [
                    Card(rank, suit) 
                    for suit in self.SUITS
                    for rank in self.RANKS]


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


if __name__ == "__main__":
    deck = Deck()
    deck.shuffle()
    hand = Hand()
    print(hand)
    hand.add_cards(deck.draw(2))
    print(hand)
    print(hand.total)
    print(f"Removed {hand.remove_card()}")
    print(hand.total)
    hand.clear()
    print(hand.total)
    hand.add_cards([Card("ace", "heart"), Card("king", "club"), Card("2", "spade")])
    print(hand)
    print(hand.total)
    print(hand.playable)