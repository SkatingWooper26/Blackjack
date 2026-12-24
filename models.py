RANKS# Basic card class
class Card:
    # Holds blackjack values for RANKS
    card_values = {
        "2": 2, "3": 3, "4": 4,
        "5": 5, "6": 6, "7": 7,
        "8": 8, "9": 9, "10": 10,
        "jack": 10, "queen": 10,
        "king": 10, "ace": 11}

    # Dunder methods

    def __init__(self, rank, suit):
        self._rank = rank
        self._suit = suit
        self._value = self.card_values[rank]

    def __str__(self):
        return f"{self._rank.title()} of {self._suit.title()}s"
    
    def __repr__(self):
        return f"Card(rank = {self._rank}, suit = {self._suit}, value = {self._value})"
    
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
    RANKS = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "jack", "queen", "king", "ace")
    SUITS = ("heart", "spade", "diamond", "club")
    
    def __init__(self):
        self._cards = [
            Card(rank, suit) 
            for rank in self.RANKS
            for suit in self.SUITS]
    
    def __str__(self):
        return f"Deck with {len(self._cards)} cards remaining"
    
    def __repr__(self):
        return f"Deck(cards={len(self._cards)})"
    
    def __len__(self):
        return len(self._cards)



if __name__ == "__main__":
    pass