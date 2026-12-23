class Creature:
    def __init__(self, title, attack, health):
        self.title = title
        self.attack = attack
        self.health = health

    def print_card(self):
        print("=== Карточка существа ===")
        print(f"Название: {self.title}")
        print(f"Запас HP: {self.health}")
        print(f"Сила удара: {self.attack}")
        print("=========================")


walker = Creature("Гниющий упырь", 10, 100)
walker.print_card()
