"""
demo_concepte.py

Script demonstrativ pentru Tema 9 - arata explicit efectul celor
2 concepte aplicate din lectia 12, folosind chiar modulele proiectului
Rugby Manager (nu un exemplu separat).

CONCEPT 1: Conventia de denumire cu underscore ("_nume") pentru
           elemente interne/private ale unui modul.
CONCEPT 2: __all__ - controlul explicit al exporturilor unui modul
           la "from modul import *".

Ruleaza:
    python3 demo_concepte.py
"""

from rugby_manager.jucatori import *      # wildcard import - respecta __all__
from rugby_manager import jucatori as jucatori_modul  # import normal, pentru comparatie


def main():
    """Demonstreaza diferenta dintre API-ul public si cel intern."""

    print("=== Ce s-a importat cu 'from rugby_manager.jucatori import *' ===")
    print("adauga_jucator disponibil? ", "adauga_jucator" in globals())
    print("afiseaza_lot disponibil?   ", "afiseaza_lot" in globals())
    print("lot_jucatori disponibil?   ", "lot_jucatori" in globals())

    # _valideaza_varsta NU a fost importat de wildcard import, desi
    # exista in modul, tocmai pentru ca incepe cu "_" si nu apare
    # in __all__. Il putem accesa doar explicit, prin modul:
    print("\n_valideaza_varsta NU e in namespace-ul curent (wildcard import):")
    print("'_valideaza_varsta' in globals() ->", "_valideaza_varsta" in globals())

    print("\nDar e accesibila explicit, prin numele complet al modulului:")
    print("jucatori_modul._valideaza_varsta(24) ->", jucatori_modul._valideaza_varsta(24))
    print("jucatori_modul._valideaza_varsta(-5) ->", jucatori_modul._valideaza_varsta(-5))

    print("\n=== Folosim API-ul public normal ===")
    adauga_jucator("Test Jucator", 22, "Centru")
    afiseaza_lot(lot_jucatori)


if __name__ == "__main__":
    main()
