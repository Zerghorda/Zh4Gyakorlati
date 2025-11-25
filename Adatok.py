class Adatok:
    def __init__(self, sor: str):
        daraboltSor = sor.strip().split(";")
        self.nap = int(daraboltSor[0])
        self.homerseklet = int(daraboltSor[1])


    def __str__(self):
        return f"Nap:{self.nap},Hőmérséklet:{self.homerseklet}"
