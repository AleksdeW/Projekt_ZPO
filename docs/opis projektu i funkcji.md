## 1. Opis projektu i jego funkcji

Symulator automatu z napojami łączący obsługę sprzedaży produktów z częściowym mechanizmem bankomatu. Funkcjonalność aplikacji została podzielona na dwie perspektywy: **klienta** oraz **właściciela** oraz **inne funkcje**.

### Perspektywa klienta
* **Podgląd produktów:** na ekranie wyświetlana jest aktualna lista dostępnych produktów wraz z ich numerem, ceną oraz dostępną ilością.
* **Wybór produktu:** klient wciska numer odpowiadający wybranemu produktowi i zatwierdza go przyciskiem `OK`. W razie pomyłki albo jak się rozmyśli może zmienić wpis przyciskiem `DEL`.
* **Płatność i zwrot:** po zatwierdzeniu produktu klient wrzuca konkretne monety (`0.5 zł`, `1 zł`, `2 zł`, `5 zł`), ich łączna suma jest na bieżąco aktualizowana na wyświetlaczu. W dowolnym momencie przed zakupem można anulować transakcję i odzyskać wrzucone monety przyciskiem `ZWROT`.
* **Finalizacja zakupu (`OK`):**
  * **Wrzucono za dużo:** produkt zostaje wydany, a automat oblicza i wydaje resztę.
  * **Wrzucono za mało:** wyświetla się komunikat *„Niewystarczająca liczba środków”*.
  * **Brak monet do wydania reszty:** automat zwraca wszystkie wrzucone przez klienta monety i wyświetla komunikat informujący o problemie (np. *„Brak monety 0.5 zł, wrzuć dokładną kwotę”*).

### Perspektywa właściciela
* **Konfiguracja asortymentu:** właściciel definiuje listę produktów w oddzielnym pliku (nazwa, ilość, cena).
* **Konfiguracja kasy:** stan początkowy monet w automacie wczytywany jest z osobnego pliku (np. `{"0.5": 10, "1": 10, "2": 10, "5": 10}`).
* **Raport:** automat automatycznie zapisuje do pliku raportu (z datą i godziną) informacje o wyczerpaniu się danego produktu lub konkretnego nominału monet tak żeby można było uzupełnić.

### Dodatkowe funkcje
* **Automatyczny podział na szufladki:** jeśli w pliku wejściowym liczba sztuk danego produktu przekracza 5, system automatycznie rozdziela go na kolejne szufladki (maksymalnie 5 sztuk w jednej).
* **Limit pojemności automatu:** automat obsługuje maksymalnie 12 szufladek. Przekroczenie tego limitu podczas wczytywania pliku skutkuje komunikatem błędu (*„Zmień liczbę produktów”*).
* **Walidacja wyboru:** wpisanie numeru nieistniejącej szufladki wywołuje komunikat *„Niewłaściwy numer szufladki”*.
* **Tryb „Jackpot”:** wpisanie ukrytego kodu (np. `2137`) wyświetla komunikat *„Jackpot”*, wydaje wszystkie dostępne w automacie produkty.
