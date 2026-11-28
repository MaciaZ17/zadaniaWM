# import klasy C z pliku stadium_c.py
from stadium_c import C

# tworzenie stadionu: slownik sektor -> liczba osob
stadium = C({"A":120, "D":150, "G":90, "K":110})
# zmiana liczby osob w sektorze G na 130
stadium.m1("G", 130)
# suma osob w sektorach G i D (130 + 150)
print(stadium.m2("GD"))    # 280
# suma osob w sektorach K, E, J - istnieje tylko K, wiec 110
print(stadium.m2("KEJ"))   # 110
