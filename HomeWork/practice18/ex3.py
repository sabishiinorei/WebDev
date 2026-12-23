class Beast:
    def __init__(self, callsign, strike, vitality):
        self.callsign = callsign
        self.strike = strike
        self.vitality = vitality

    def show_status(self):
        print("=== Досье ===")
        print(f"Позывной: {self.callsign}")
        print(f"Очки жизни: {self.vitality}")
        print(f"Атака: {self.strike}")
        print("=============")

    def evolve(self):
        self.strike += 5
        print(f"{self.callsign} проходит мутацию: атака выросла на 5.")

    def recover(self):
        self.vitality += 10
        print(f"{self.callsign} берёт передышку: запас жизни подрос на 10.")


lycan = Beast("Люкан", 15, 90)
lycan.show_status()
lycan.evolve()
lycan.show_status()
lycan.recover()
lycan.show_status()
