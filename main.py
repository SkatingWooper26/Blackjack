from cardgame.cards import Deck, Hand
from cardgame.people import Person

deck = Deck()
player = Person("Player")

player.add_cards(deck.draw(2))
print(player)
print(player.__repr__())