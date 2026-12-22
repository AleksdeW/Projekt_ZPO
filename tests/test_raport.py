import pytest
from klasy.raport import Raport

def test_pusty_raport():
    s = Raport()
    wynik = s.generuj_raport()
    assert "0.00" in wynik
    assert "brak sprzedaży" in wynik

def test_dodaj_transakcje_liczenie_sztuk():
    s = Raport()
    s.dodaj_transakcje("Cola", 3.00)
    s.dodaj_transakcje("Woda", 4.00)
    s.dodaj_transakcje("Cola", 3.00)

    wynik = s.generuj_raport()

    assert "10.00" in wynik
    assert "Cola: 2" in wynik
    assert "Woda: 1" in wynik

def test_czy_braki():
    s = Raport()
    info = "brak cola"
    s.brak(info)
    wynik = s.generuj_raport()

    assert "brak cola" in wynik

def test_czy_zapis_do_pliku(tmp_path):
    s  = Raport()
    sciezka = tmp_path / "raport.txt"
    s.zapisz_do_pliku(sciezka)

    assert sciezka.exists()
    assert sciezka.read_text(encoding="utf-8") == s.generuj_raport()

