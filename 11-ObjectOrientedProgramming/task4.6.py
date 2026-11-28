# import klasy BankAccount z pliku bank_account.py
from bank_account import BankAccount

# tworzenie konta bankowego o podanym numerze (saldo startowe 0)
account = BankAccount("12 3456 5555 9090 1111 0000 7722")
# wypisanie salda (0,00)
account.show_balance()
# wplata 25,30 zl
account.deposit(25.30)
# wypisanie salda (25,30)
account.show_balance()
# proba wyplaty 31,70 zl - za malo pieniedzy, wypisze komunikat
account.withdraw(31.70)
# wypisanie salda (bez zmian, 25,30)
account.show_balance()
# wyplata 14 zl
account.withdraw(14)
# wypisanie salda (11,30)
account.show_balance()
