# definicja klasy C opisujacej pracownika
class C:
    # konstruktor - przyjmuje imie, nazwisko, wiek i staz pracy
    def __init__(self, first_name, last_name, age, seniority):
        # zapisanie imienia
        self.first_name = first_name
        # zapisanie nazwiska
        self.last_name = last_name
        # zapisanie wieku
        self.age = age
        # zapisanie stazu pracy
        self.seniority = seniority

    # metoda specjalna __str__ - okresla, jaki tekst pokaze print(obiekt)
    def __str__(self):
        # sklejenie: nazwisko + pierwsza litera imienia ([0]) + staz, np. MayA7
        result = f"{self.last_name}{self.first_name[0]}{self.seniority}"
        # sprawdzenie, czy pracownik jest pelnoletni
        if self.age >= 18:
            # pelnoletni - zwraca tekst wielkimi literami
            return result.upper()
        # niepelnoletni
        else:
            # zwraca tekst malymi literami
            return result.lower()
