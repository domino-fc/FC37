# Napisz program do obsługi ładowarki paczek. Po uruchomieniu, aplikacja pyta ile paczek chcesz wysłać,
# a następnie wymaga podania wagi dla każdej z nich.
#
# Na koniec działania program powinien wyświetlić w podsumowaniu:
#
# Liczbę paczek wysłanych
# Liczbę kilogramów wysłanych
# Suma "pustych" - kilogramów (brak optymalnego pakowania). Liczba paczek * 20 - liczba kilogramów wysłanych
# Która paczka miała najwięcej "pustych" kilogramów, jaki to był wynik
#
# Restrykcje:
#
# Waga elementów musi być z przedziału od 1 do 10 kg.
# Każda paczka może maksymalnie zmieścić 20 kilogramów towaru.
# W przypadku, jeżeli dodawany element przekroczy wagę towaru, ma zostać dodany do nowej paczki, a obecna wysłana.
# W przypadku podania wagi elementu mniejszej od 1kg lub większej od 10kg, dodawanie paczek zostaje zakończone i
# wszystkie paczki są wysłane. Wyświetlane jest podsumowanie.
#
# Przykład 1:
#
# Ilość elementów: 2
# Wagi elementów: 7, 9
# Podsumowanie:
#
# Wysłano 1 paczkę (7+9)
# Wysłano 16 kg
# Suma pustych kilogramów: 4kg
# Najwięcej pustych kilogramów ma paczka 1 (4kg)
#
# Przykład 2:
#
#  Ilość elementów: 6
# Wagi elementów: 3, 6, 5, 8, 2, 3
# Podsumowanie:
#
# Wysłano 2 paczki (3+6+5, 8+2+3)
# Wysłano 27 kg
# Suma pustych kilogramów: 13kg
# Najwięcej pustych kilogramów ma paczka 2 (7kg)
#
# Przykład 3:
#  Ilość elementów: 8
#
# Wagi elementów: 7, 14
#  Podsumowanie:
# Wysłano 1 paczkę (7)
# Wysłano 7 kg
# Suma pustych kilogramów: 13kg
# Najwięcej pustych kilogramów ma paczka 13

MAX_WAGA_PACZKI = 20
waga_elementow = 0
waga_elementow_w_paczce = 0
wyslane_paczki = 0
aktualna_paczka = 1
max_puste_kilogramy = 0
puste_kilogramy = {}

print("Podaj ilość elementów")
ilosc_elementow = int(input())

for i in range(1, ilosc_elementow + 1):
    print("Podaj wagę elementu {} [kg]".format(i))
    waga_elementu = int(input())

    if (waga_elementu >= 1) and (waga_elementu <= 10):
        if (waga_elementow_w_paczce + waga_elementu) > MAX_WAGA_PACZKI:
            puste_kilogramy[aktualna_paczka] = MAX_WAGA_PACZKI - waga_elementow_w_paczce
            aktualna_paczka = aktualna_paczka + 1
            wyslane_paczki = wyslane_paczki + 1
            waga_elementow_w_paczce = waga_elementu
        else:
            waga_elementow_w_paczce = waga_elementow_w_paczce + waga_elementu

        waga_elementow = waga_elementow + waga_elementu

        if (i == ilosc_elementow):
            puste_kilogramy[aktualna_paczka] = MAX_WAGA_PACZKI - waga_elementow_w_paczce
            wyslane_paczki = wyslane_paczki + 1
    else:
        puste_kilogramy[aktualna_paczka] = MAX_WAGA_PACZKI - waga_elementow_w_paczce
        if (puste_kilogramy[aktualna_paczka] != MAX_WAGA_PACZKI):
            wyslane_paczki = wyslane_paczki + 1
        break

max_puste_kilogramy = max(puste_kilogramy.values())

for key, value in puste_kilogramy.items():
    if value == max_puste_kilogramy:
        max_puste_kilogramy_index = key

print("Wysłano {} paczek".format(wyslane_paczki))
print("Wysłano {} kilogramów".format(waga_elementow))
print("Suma pustych kilogramów: {}".format(MAX_WAGA_PACZKI * (wyslane_paczki) - waga_elementow))
print("Najwięcej pustych kilogramów {} ma paczka {} ".format(max_puste_kilogramy, max_puste_kilogramy_index))












