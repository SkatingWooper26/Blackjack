
# Basic card class
class Card:
    # Holds blackjack values for ranks
    card_values = {
        "2": 2, "3": 3, "4": 4,
        "5": 5, "6": 6, "7": 7,
        "8": 8, "9": 9, "10": 10,
        "jack": 10, "queen": 10,
        "king": 10, "ace": 11}

    # Dunder methods
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __str__(self):
        return f"{self.rank.title()} of {self.suit.title()}s"
    
    # Retrieve methods
    def get_value(self):
        return self.card_values[self.rank]

if __name__ == "__main__":
    c1 = Card("ace", "heart")
    print(c1)