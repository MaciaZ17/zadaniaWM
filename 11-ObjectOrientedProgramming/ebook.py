# ebook.py
# definicja klasy EBook opisujacej ksiazke elektroniczna
class EBook:
    # konstruktor - przyjmuje tytul, autora i liczbe stron
    def __init__(self, title, author, pages):
        # zapisanie tytulu
        self.title = title
        # zapisanie autora
        self.author = author
        # zapisanie liczby stron
        self.pages = pages
        # aktualna strona, na start pierwsza
        self.current_page = 1
        # czy ksiazka jest otwarta, na start zamknieta
        self.is_open = False

    # metoda otwierajaca ksiazke
    def open(self):
        # ustawienie stanu na otwarta
        self.is_open = True

    # metoda zamykajaca ksiazke
    def close(self):
        # ustawienie stanu na zamknieta
        self.is_open = False

    # metoda przechodzaca na nastepna strone
    def next_page(self):
        # strone mozna zmienic tylko, gdy ksiazka jest otwarta
        if self.is_open:
            # nie mozna wyjsc za ostatnia strone
            if self.current_page < self.pages:
                # zwiekszenie numeru strony o 1
                self.current_page += 1
        # gdy ksiazka jest zamknieta
        else:
            # wypisanie komunikatu, ze ksiazka jest zamknieta
            print('Book is closed.')

    # metoda cofajaca na poprzednia strone
    def previous_page(self):
        # strone mozna zmienic tylko, gdy ksiazka jest otwarta
        if self.is_open:
            # nie mozna cofnac sie przed pierwsza strone
            if self.current_page > 1:
                # zmniejszenie numeru strony o 1
                self.current_page -= 1
        # gdy ksiazka jest zamknieta
        else:
            # wypisanie komunikatu, ze ksiazka jest zamknieta
            print('Book is closed.')

    # metoda wypisujaca tytul, autora i aktualna strone / liczbe stron
    def show_status(self):
        # wypisanie stanu ksiazki, np. Dune by Frank Herbert, page 1/412
        print(f'{self.title} by {self.author}, page {self.current_page}/{self.pages}')
