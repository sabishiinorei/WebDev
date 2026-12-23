class Fiend:
    def __init__(self, alias):
        self.alias = alias

    def greet(self):
        print(f"Перед тобой {self.alias}, мне срочно нужна добыча.")


entity = Fiend("Ночной охотник")
entity.greet()
