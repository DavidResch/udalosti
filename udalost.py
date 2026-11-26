import datetime


class Udalost:
    def __init__(self, cas, nazev):
        hh, mm = cas.split(":")
        self.cas = datetime.datetime.now().replace(hour=int(hh), minute=int(mm))
        self.cas_konec = datetime.datetime.now().replace(hour=int(hh) + int(trvani)//60, minute=int(mm)+int(trvani)//60)
        self.nazev = nazev


if __name__ == "__main__":
    seznam = []
    while True:
        vstup = input("Zadej událost (hh:mm mm - nazev): ")
        if vstup == "q":
            break
        try:
            if "-" in vstup:
                cas, trvani, nazev = vstup.split("-", 2)
            else:
                cas, trvani, nazev = vstup.split(" ", 2)
        except ValueError:
            print("Byla nalezena chyba")
            continue
        cas, trvani, nazev = vstup.split("-", 2)
        u = Udalost(cas, trvani, nazev)
        seznam.append(u)
        ordered = sorted(seznam, key=lambda x: x.cas)
        for u in ordered:
            print(u.cas, u.cas_konec, u.nazev)
