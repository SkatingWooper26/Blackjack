from .person import Person

class Player(Person):
    def __init__(self, name: str) -> None:
        super().__init__(name)
        self._chips = 100