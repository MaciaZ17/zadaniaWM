# statistics_class.py
# definicja klasy Statistics liczacej statystyki z listy liczb
class Statistics:
    # konstruktor - tworzy pusta liste na liczby
    def __init__(self):
        # pusta lista, do ktorej beda dodawane liczby
        self.numbers = []

    # metoda dodajaca liczbe do listy
    def add_number(self, number):
        # dopisanie liczby na koniec listy
        self.numbers.append(number)

    # metoda wypisujaca wszystkie liczby
    def show_numbers(self):
        # kazda liczba zamieniana na tekst (str) i laczona spacjami (join)
        print('Numbers:', ' '.join(str(n) for n in self.numbers))

    # metoda zwracajaca najwieksza liczbe
    def maximum(self):
        # max zwraca najwiekszy element listy
        return max(self.numbers)

    # metoda zwracajaca najmniejsza liczbe
    def minimum(self):
        # min zwraca najmniejszy element listy
        return min(self.numbers)

    # metoda zwracajaca srednia
    def mean(self):
        # srednia = suma liczb podzielona przez ich ilosc
        return sum(self.numbers) / len(self.numbers)

    # pierwsza wersja mediany - Python bierze pod uwage tylko ostatnia definicja metody o tej nazwie, wiec ta nie jest uzywana
    def median(self):
        # posortowana kopia listy
        sorted_nums = sorted(self.numbers)
        # ilosc liczb
        n = len(sorted_nums)
        # sprawdzenie, czy liczb jest nieparzyscie
        if n % 2 == 1:
            # zwraca srednia
            return sum(self.numbers) / len(self.numbers)

    # metoda zwracajaca mediane (srodkowa wartosc po posortowaniu)
    def median(self):
        # posortowanie liczb od najmniejszej do najwiekszej
        sorted_nums = sorted(self.numbers)
        # ilosc liczb
        n = len(sorted_nums)
        # sprawdzenie, czy liczb jest nieparzyscie (reszta z dzielenia przez 2 rowna 1)
        if n % 2 == 1:
            # przy nieparzystej ilosci mediana to element ze srodka (// to dzielenie bez reszty)
            return sorted_nums[n // 2]
        # przy parzystej ilosci liczb
        else:
            # mediana to srednia dwoch srodkowych elementow
            return (sorted_nums[n // 2 - 1] + sorted_nums[n // 2]) / 2

    # metoda wypisujaca wszystkie statystyki
    def show_statistics(self):
        # wypisanie maksimum
        print('Maximum:', self.maximum())
        # wypisanie minimum
        print('Minimum:', self.minimum())
        # wypisanie sredniej
        print('Mean:', self.mean())
        # wypisanie mediany
        print('Median:', self.median())
