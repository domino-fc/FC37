
def wypisz_menu():
    print("Dostępne komendy:")
    print("saldo * sprzedaż * zakup * konto * lista * magazyn * przegląd * koniec")
    print("Podaj komendę: ")

stan_konta = 0.0

wypisz_menu()
magazyn = list(list())
komenda =""
zapamietane_komendy = []

while komenda != "koniec":
    komenda = input()

    if komenda == "saldo":
        zapamietane_komendy.append("saldo")
        print("Podaj kwotę do dodania lub odjęcia z konta")
        kwota = float(input())
        if (stan_konta + kwota < 0):
            print("Stan konta nie pozwala na operacje")
        else:
            stan_konta = stan_konta + kwota
        wypisz_menu()
    elif komenda == "konto":
        print("{}".format(stan_konta))
        wypisz_menu()
    elif komenda == "zakup":
        zapamietane_komendy.append("zakup")
        print("Podaj nazwę produktu")
        produkt = input()
        print("Podaj cenę produktu")
        cena = float(input())
        print("Podaj ilość")
        ilosc = int(input())

        if (stan_konta - cena * ilosc < 0):
            print("Stan konta nie pozwala na zakup")
        else:
            stan_konta = stan_konta - cena * ilosc

            if len(magazyn) == 0:
                magazyn.append([produkt, cena, ilosc])
            else:
                produkt_istnieje = False
                for element_magazyn in magazyn:
                    if produkt == element_magazyn[0]:
                        produkt_istnieje = True
                        if element_magazyn[1] == cena:
                            element_magazyn[2] = element_magazyn[2] + ilosc
                            break
                        else:
                            magazyn.append([produkt, cena, ilosc])
                            break

                if not produkt_istnieje:
                    magazyn.append([produkt, cena, ilosc])
        wypisz_menu()
    elif komenda == "sprzedaz":
        zapamietane_komendy.append("sprzedaz")
        print("Podaj nazwę produktu")
        produkt = input()
        print("Podaj cenę produktu")
        cena = float(input())
        print("Podaj ilość")
        ilosc = int(input())

        ilosc_produktow = 0
        for element_magazyn in magazyn:
            if produkt == element_magazyn[0]:
                ilosc_produktow = ilosc_produktow + 1

        if ilosc_produktow == 0:
            print("Brak produktów w magazynie")

        if ilosc_produktow > 1:
            print("Istnieje wiecej niz jeden produkt o tej nazwie w magazynie. ")
            for i in range(1, len(magazyn) + 1):
                if produkt == magazyn[i-1][0]:
                    print("[{}] {}".format(i,magazyn[i-1]))
            print("Podaj ktory chcesz sprzedać: ")
            numer_produktu = int(input())

            wybrany_produkt = magazyn[numer_produktu-1]
            if wybrany_produkt[2] > ilosc:
                wybrany_produkt[2] = wybrany_produkt[2] - ilosc
                stan_konta = stan_konta + cena * ilosc
            elif wybrany_produkt[2] == ilosc:
                magazyn.remove(wybrany_produkt)
                stan_konta = stan_konta + cena * ilosc
            else:
                print("Nie można sprzedać {} sztuk produktu. Dostępne jedynie {} sztuk w magazynie".
                format(ilosc, wybrany_produkt[2]))
            wypisz_menu()
        else:
            for element_magazyn in magazyn:
                if produkt == element_magazyn[0]:
                    if element_magazyn[2] > ilosc:
                        element_magazyn[2] = element_magazyn[2] - ilosc
                        stan_konta = stan_konta + cena * ilosc
                        break
                    elif element_magazyn[2] == ilosc:
                        magazyn.remove(element_magazyn)
                        stan_konta = stan_konta + cena * ilosc
                        break
                    else:
                        print("Nie można sprzedać {} sztuk produktu. Dostępne jedynie {} sztuk w magazynie".
                                  format(ilosc,element_magazyn[2]))
                        break
        wypisz_menu()
    elif komenda == "lista":
        for e in magazyn:
            print(e)
        wypisz_menu()
    elif komenda == "magazyn":
        print("Podaj nazwe produktu: ")
        produkt = input()

        for e in magazyn:
            if e[0] == produkt:
                print(e)
        wypisz_menu()
    elif komenda == "przeglad":
        print("Podaj indeks od: ")
        indeks_od_str = input()
        if indeks_od_str == "":
            indeks_od = 0
            indeks_do = len(zapamietane_komendy) - 1
        else:
            indeks_od = int(indeks_od_str)

        print("Podaj indeks do: ")
        indeks_do_str = input()
        if indeks_do_str == "":
            indeks_od = 0
            indeks_do = len(zapamietane_komendy) -1
        else:
            indeks_do = int(indeks_do_str)

        if (indeks_od < 0) or (indeks_do > len(zapamietane_komendy) - 1):
            print("Indeksy poza zakresem. Dostępne zapisy : ")
            indeks_od = 0
            indeks_do = len(zapamietane_komendy) - 1

        for i in range(indeks_od , indeks_do + 1):
            print (zapamietane_komendy[i])

        wypisz_menu()
    else:
        wypisz_menu()