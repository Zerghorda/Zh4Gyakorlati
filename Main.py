from Beolvasas import fajlBeolvasas
from Adatbekeres import adatKeresFh
from AdatokKiiratasa import kiiratasok

adatok = fajlBeolvasas()
Fhadatok = adatKeresFh()
kiiratasok(adatok,Fhadatok)