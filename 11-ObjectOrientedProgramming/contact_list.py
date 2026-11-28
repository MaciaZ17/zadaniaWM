# definicja klasy ContactList przechowujacej liste kontaktow
class ContactList:
    # konstruktor - tworzy pusta liste kontaktow
    def __init__(self):
        # pusta lista na obiekty Contact
        self.contacts = []

    # metoda dodajaca kontakt do listy
    def add_contact(self, contact):
        # dopisanie obiektu kontaktu na koniec listy
        self.contacts.append(contact)

    # metoda wypisujaca wszystkie kontakty
    def show_contacts(self):
        # petla po kazdym kontakcie z listy
        for contact in self.contacts:
            # wypisanie imienia, e-maila i telefonu kontaktu
            print(contact.name, contact.email, contact.telephone)
