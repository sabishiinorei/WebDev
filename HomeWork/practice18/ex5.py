class Inventory:
    def __init__(self,gold):
        self.__gold = gold 

    def get_gold(self):
        return f"В кошельке {self.__gold} проклятых монет"

    def change_gold(self,amount):
        count = self.__gold + amount
        if count <= 0: 
            print("Нелостаточнор монет лдля сделки")
        else:
            return count


gold = Inventory(10)
print(gold.change_gold(-10))