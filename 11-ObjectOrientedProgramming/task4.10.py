# import klasy C z pliku points_c.py
from points_c import C

# tworzenie obiektu z lista punktow [x, y]
obj = C([[2,3],[1,8],[-6,4],[3,-7]])
# sprawdzenie, czy co najmniej 2 punkty maja obie wspolrzedne dodatnie
print(obj.m(2))   # True
# sprawdzenie, czy co najmniej 3 punkty maja obie wspolrzedne dodatnie
print(obj.m(3))   # False
