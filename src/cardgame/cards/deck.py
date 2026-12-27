from .card import Card
import random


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

