# import klasy Contact z pliku contact.py
from contact import Contact
# import klasy ContactList z pliku contact_list.py
from contact_list import ContactList

# tworzenie pustej listy kontaktow
contact_list = ContactList()
# dodanie kontaktu John Brown (najpierw tworzony jest obiekt Contact, potem dodawany do listy)
contact_list.add_contact(Contact("John Brown", "brown@onet.pl", "555234000"))
# dodanie kontaktu Anna May
contact_list.add_contact(Contact("Anna May", "am@o2.pl", "232000199"))
# dodanie kontaktu George Small
contact_list.add_contact(Contact("George Small", "smallg@google.pl", "222999100"))
# dodanie kontaktu Paola Big
contact_list.add_contact(Contact("Paola Big", "bigpaola@poczta.pl", "100200300"))

# wypisanie wszystkich kontaktow
contact_list.show_contacts()
