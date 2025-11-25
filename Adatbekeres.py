def adatKeresFh():
    adatok =[]
    db: int = 0
    while db < 7:
        try:
            adat = int(input("Adjon meg egy hőmérsékletet (-50 és 50 között):"))
            if adat >50 or adat <-50:
                print("Nem meg felelő adatod adott meg! Az adat -50 és 50 között kell ,hogy legyen!")
            else:
                db += 1
                adatok.append(adat)
        except:
            print("Csak egész számot adhatmeg!")
    return adatok