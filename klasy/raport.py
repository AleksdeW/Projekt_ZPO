from datetime import datetime

class Raport:
    def __init__(self):
        self._utarg = 0.0
        self._sprzedane = {}
        self._braki = []

    def dodaj_transakcje(self, nazwa_produktu, cena):
        if cena <= 0:
            raise ValueError("niewłaściwa wartość ceny")

        self._utarg += cena
        self._sprzedane[nazwa_produktu] = self._sprzedane.get(nazwa_produktu, 0) + 1

    def brak(self, info):
        czas = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._braki.append(f"{czas}: {info}")

    def generuj_raport(self):
        data = datetime.now().strftime("%Y-%m-%d")
        tekst = [f"RAPORT ({data})", f"Utarg ({self._utarg:.2f})", "", "Sprzedane produkty:"]
        if self._sprzedane:
            for produkt, ilosc in self._sprzedane.items():
                tekst.append(f"{produkt}: {ilosc}")
        else:
            tekst.append("brak sprzedaży")

        tekst.append("")
        tekst.append("Braki: ")

        if self._braki:
            for brak in self._braki:
                tekst.append(f"{brak}")
        else:
            tekst.append("brak zgłoszeń")

        return "\n".join(tekst)

    def zapisz_do_pliku(self, raport):
        with open(raport, "w", encoding="utf-8") as plik:
            plik.write(self.generuj_raport())







