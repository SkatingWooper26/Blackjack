import random


# Basic card class
class Card:
    # Holds blackjack values for ranks (and sorting)
    BLACKJACK_VALUES = frozendict({
        "2": 2, "3": 3, "4": 4,
        "5": 5, "6": 6, "7": 7,
        "8": 8, "9": 9, "10": 10,
        "jack": 10, "queen": 10,
        "king": 10, "ace": 11})

    SORTING_VALUES = frozendict({
        "2": 2, "3": 3, "4": 4,
        "5": 5, "6": 6, "7": 7,
        "8": 8, "9": 9, "10": 10,
        "jack": 11, "queen": 13,
        "king": 13, "ace": 14})

    SUIT_VALUES = frozendict({"heart": 0, "spade": 1,
                   "diamond": 2, "club": 3})

    # Dunder methods

    def __init__(self, rank: str, suit: str):
        self._rank = rank
        self._suit = suit
        self._value = self.BLACKJACK_VALUES[rank]

    def __str__(self):
        return f"{self._rank.title()} of {self._suit.title()}s"
    
    def __repr__(self):
        return f"Card(rank = {self._rank}, suit = {self._suit}, value = {self._value})"

    
    def __lt__(self, other: Card):
        if not isinstance(other, Card):
            raise NotImplementedError("Card object must be compared with other card object")

        if self._value == other._value:
            return self.SUIT_VALUES[self._suit] < self.SUIT_VALUES[other.suit]
        return self.SORTTING_VALUE[self._suit] < self.SORTTING_VALUE[other.suit]
    
    # Retrieve methods

    @property # Decorator to make it read only
    def value(self):
        return self._value
    
    @property
    def rank(self):
        return self._rank
    
    @property
    def suit(self):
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
    
    def __init__(self):
        self._cards: list = []
        self.reset()
    
    # Dunder methods

    def __str__(self):
        return f"Deck with {len(self._cards)} cards remaining"
    
    def __repr__(self):
        return f"Deck(cards={self._cards})"
    
    def __len__(self):
        return len(self._cards)

    # Other Methods

    def shuffle(self):
        random.shuffle(self._cards)

    def sort(self):
        self._cards.sort()

    def draw(self, amount: int):
        if amount <= 0 :
            raise ValueError("Cannot draw a negative amount of cards from the deck")
        if amount > len(self._cards):
            raise ValueError("Cannot draw more cards then there are in deck")
        return [self._cards.pop() for _ in range(amount)]

    def reset(self):
        self._cards: list = [
                    Card(rank, suit) 
                    for suit in self.SUITS
                    for rank in self.RANKS]


class Hand:

    # Dunder methods

    def __init__(self):
        self._cards = []
        self._total = 0

    def __str__(self):
        if not self._cards:
            return "Empty Hand"
        return ", ".join(str(card) for card in self._cards)
    
    # Properties

    @property
    def total(self):
        self.calculate_total()
        return self._total    

    # Other methods

    def add_card(self, cards: list[Card | None]):
        for card in cards:
            if isinstance(card, Card):
                self._cards.append(card)
            elif card is None:
                pass
            else:
                raise ValueError("Unexpected item added to hand class")

    def calculate_total(self):
        self._total = sum(card.value for card in self._cards)

if __name__ == "__main__":
    deck = Deck()
    deck.shuffle()
    hand = Hand()
    print(hand)
    hand.add_card(deck.draw(2))
    print(hand)
    print(hand.total)
