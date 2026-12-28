from cardgame.cards import Deck, Hand
from cardgame.people import Player

deck = Deck()
player = Player("Bob")

player.add_cards(deck.draw(2))
print(f"{player.name} has {player.hand}")