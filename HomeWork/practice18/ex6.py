class NocturnalLord:
    def __init__(self, moniker, hunger):
        self.__moniker = moniker
        self.__hunger = hunger

    def read_moniker(self):
        return self.__moniker

    def read_hunger(self):
        return self.__hunger

    def update_hunger(self, level):
        if 0 <= level <= 100:
            self.__hunger = level
            print(f"Текущая жажда: {self.__hunger}")
        else:
            print("Некорректное значение: шкала жажды лежит в пределах 0..100.")


archon = NocturnalLord("Балор", 99)
archon.update_hunger(100)
archon.update_hunger(1000)
