"""
Modulul jucatori.py

Gestioneaza lista jucatorilor din lot. Fiecare jucator este reprezentat
ca un dictionar cu cheile: nume (string), varsta (integer),
post (string) si activ (boolean - daca jucatorul e disponibil sau
accidentat).
"""

# CONCEPT 2 (lectia 12): __all__ controleaza explicit ce se exporta
# atunci cand cineva foloseste "from jucatori import *". Doar numele
# din aceasta lista devin disponibile; restul (inclusiv functiile
# interne marcate cu underscore) raman ascunse la wildcard import.
__all__ = ["adauga_jucator", "afiseaza_lot", "lot_jucatori"]

# Comentariu: lista principala cu jucatorii din lot; se completeaza
# prin functia adauga_jucator().
lot_jucatori = []


def _valideaza_varsta(varsta):
    """
    Functie interna (privata) de validare.

    CONCEPT 1 (lectia 12): prefixul "_" marcheaza, prin conventie,
    ca aceasta functie este de uz intern al modulului si nu face
    parte din interfata publica a lui jucatori.py. Nu apare in
    __all__ si nu ar trebui apelata direct din alte module.

    Returneaza:
        bool: True daca varsta este un numar intreg pozitiv rezonabil
    """
    return isinstance(varsta, int) and 0 < varsta < 60


def adauga_jucator(nume, varsta, post, activ=True):
    """
    Adauga un jucator nou in lotul echipei.

    Parametri:
        nume (str): numele jucatorului
        varsta (int): varsta jucatorului
        post (str): postul de joc (ex. "Pilier", "Fundas")
        activ (bool): True daca jucatorul este disponibil pentru joc

    Returneaza:
        dict: dictionarul jucatorului nou creat si adaugat in lot,
              sau None daca varsta nu este valida
    """
    if not _valideaza_varsta(varsta):  # folosim functia interna pentru validare
        print(f"Varsta invalida pentru {nume}: {varsta}")
        return None

    jucator = {
        "nume": nume,
        "varsta": varsta,
        "post": post,
        "activ": activ,
    }
    lot_jucatori.append(jucator)
    return jucator


def afiseaza_lot(lot):
    """
    Afiseaza toti jucatorii din lot, marcand cei inactivi (accidentati).

    Parametri:
        lot (list): lista de dictionare cu jucatori
    """
    print("\n--- Lot jucatori ---")
    for jucator in lot:  # structura FOR peste lista de jucatori
        stare = "activ" if jucator["activ"] else "indisponibil"
        print(f"{jucator['nume']} | {jucator['post']} | {jucator['varsta']} ani | {stare}")
