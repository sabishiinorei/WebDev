class Undead:
    def __init__(self, label, hp):
        self.label = label
        self.hp = hp

    def show_info(self):
        print("=== Карточка ===")
        print(f"Имя: {self.label}")
        print(f"Здоровье: {self.hp}")
        print("================")

    def take_hit(self):
        incoming_dmg = int(input("Укажи входящий урон: "))
        self.hp -= incoming_dmg
        if self.hp > 0:
            print(f"{self.label} держится, осталось {self.hp} HP.")
        else:
            print(f"{self.label} выведен из строя.")


butcher = Undead("Мясник", 100)
butcher.take_hit()
