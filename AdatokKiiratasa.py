import statistics
def kiiratasok(adatok,fhadatok):
    Amin = 0
    Fhmin = 0
    Amax = 0
    Fhmax = 0

    with open("riport.csv", "w", encoding="latin2") as f:
        f.write("Bevitt")
        f.write("Nap;\t  Hőmérseklet;\t Felhasználötöl bekért hömérséklet;\t Külöbség;")
        for i in range(len(adatok)):
            f.write(f"{i+ 1};\t{adatok.homerseklet[i]};\t {fhadatok.homerseklet[i]};\t {adatok.homerseklet[i]-fhadatok.homerseklet[i]};")
            if(adatok.homerseklet[i] < adatok.homerseklet[Amin]):
                Amin = i
            if(fhadatok.homerseklet[i] < fhadatok.homerseklet[Fhmin]):
                Fhmin = i
            if(adatok.homerseklet[i] > adatok.homerseklet[Amax]):
                Amax = i
            if(fhadatok.homerseklet[i] > fhadatok.homerseklet[Fhmax]):
                Fhmax = i
        f.write(f"Legkissebb érték: {adatok.homerseklet[Amin]}, {fhadatok.homerseklet[Fhmin]};")
        f.write(f"Napja:{Amin + 1}, {Fhmin + 1};")
        f.write(f"Legnagyobb érték: {adatok.homerseklet[Amax], fhadatok.homerseklet[Fhmax]};")
        f.write(f"Napja:{Amax + 1}, {Fhmax + 1};")
        f.write(f"A kapott értékek álaga:{sum(adatok.homerseklet)/int(len(adatok))};")
        f.write(f"A bevitt értékek álaga:{sum(fhadatok.homerseklet) / int(len(fhadatok))}")
        f.write(f"A kapott értékek mediánja:{statistics.median(adatok.homerseklet)};")
        f.write(f"A bevitt értékek mediánja:{statistics.median(fhadatok)};")
