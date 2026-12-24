
class Card:
    card_values = {
        "2": 2, "3": 3, "4": 4,
        "5": 5, "6": 6, "7": 7,
        "8": 8, "9": 9, "10": 10,
        "jack": 10, "queen": 10,
        "king": 10, "ace": 11}

    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __str__(self):
        return f"{self.rank.title()} of {self.suit.title()}s"

if __name__ == "__main__":
    c1 = Card("ace", "heart")
    print(c1)