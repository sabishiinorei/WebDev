class Lycanthrope:
    def __init__(self, codename):
        base_power = 15
        start_form = "Человек"
        self.__codename = codename
        self.__form = start_form
        self.__power = base_power

    def read_state(self):
        return f"Объект {self.__codename}: форма «{self.__form}», атака {self.__power}."

    def toggle_form(self):
        if self.__form == "Человек":
            self.__form = "Волк"
            self.__power = 45
            print(f"{self.__codename} переходит в облик зверя!")
        else:
            self.__form = "Человек"
            self.__power = 15
            print(f"{self.__codename} возвращает человеческий облик.")


subject = Lycanthrope("HBH")
print(subject.read_state())
subject.toggle_form()
print(subject.read_state())
subject.toggle_form()
print(subject.read_state())
subject.toggle_form()
subject.toggle_form()
