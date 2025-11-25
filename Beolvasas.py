import Adatok


def fajlBeolvasas():
    adatokLista = []
    with open("Adatok.csv","r", encoding="latin2" ) as f:
        f.readline()
        sorok = f.readlines()
        for sor in sorok:
            sor = sor.strip()
        adatokObj = Adatok.Adatok(sor)
        adatokLista.append(adatokObj)
    return adatokLista
