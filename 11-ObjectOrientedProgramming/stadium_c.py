# definicja klasy C opisujacej stadion z sektorami
class C:
    # konstruktor - przyjmuje slownik: litera sektora -> liczba osob
    def __init__(self, sectors):
        # zapisanie slownika sektorow
        self.sectors = sectors

    # metoda ustawiajaca liczbe osob n w sektorze s
    def m1(self, s, n):
        # zapisanie nowej wartosci pod kluczem s w slowniku
        self.sectors[s] = n

    # metoda liczaca laczna liczbe osob w sektorach podanych jako napis, np. "GD"
    def m2(self, s):
        # suma osob, na start 0
        total = 0
        # petla po kazdej literze z napisu
        for letter in s:
            # sprawdzenie, czy taki sektor istnieje w slowniku
            if letter in self.sectors:
                # dodanie liczby osob z tego sektora do sumy
                total += self.sectors[letter]
        # zwraca wyliczona sume
        return total
