# definicja klasy C przechowujacej liste punktow
class C:
    # konstruktor - przyjmuje liste punktow, kazdy punkt to [x, y]
    def __init__(self, points):
        # zapisanie listy punktow
        self.points = points

    # metoda sprawdzajaca, czy co najmniej n punktow lezy w pierwszej cwiartce (x > 0 i y > 0)
    def m(self, n):
        # licznik punktow spelniajacych warunek
        count = 0
        # petla po kazdym punkcie z listy
        for point in self.points:
            # wspolrzedna x to pierwszy element punktu
            x = point[0]
            # wspolrzedna y to drugi element punktu
            y = point[1]
            # sprawdzenie, czy obie wspolrzedne sa dodatnie
            if x > 0 and y > 0:
                # zwiekszenie licznika o 1
                count += 1
        # zwraca True, gdy takich punktow jest co najmniej n, w przeciwnym razie False
        return count >= n
