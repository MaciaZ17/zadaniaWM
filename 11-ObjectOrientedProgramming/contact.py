# definicja klasy Contact opisujacej jeden kontakt w telefonie
class Contact:
    # konstruktor - przyjmuje imie i nazwisko, e-mail i numer telefonu
    def __init__(self, name, email, telephone):
        # zapisanie imienia i nazwiska
        self.name = name
        # zapisanie adresu e-mail
        self.email = email
        # zapisanie numeru telefonu
        self.telephone = telephone
