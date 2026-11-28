# import klasy Statistics z pliku statistics_class.py
from statistics_class import Statistics

# tworzenie obiektu do liczenia statystyk
stats = Statistics()
# petla po kazdej liczbie z listy
for n in [12, 37, 6, 9, 17]:
    # dodanie liczby do obiektu statystyk
    stats.add_number(n)

# wypisanie wszystkich dodanych liczb
stats.show_numbers()
# wypisanie maksimum, minimum, sredniej i mediany
stats.show_statistics()
