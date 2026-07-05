"""
Modulul prezenta.py

Gestioneaza prezenta jucatorilor la un antrenament, folosind un set
(pentru a evita inregistrarea de doua ori a aceluiasi jucator) si o
structura WHILE pentru a procesa lista de sosiri pe rand.
"""


# CONCEPT 2 (lectia 12): __all__ - se exporta doar interfata publica
# a modulului la "from prezenta import *".
__all__ = ["inregistreaza_prezenta", "jucatori_absenti"]


def _normalizeaza_nume(nume):
    """
    Functie interna (privata) - elimina spatiile in plus si uniformizeaza
    literele mari/mici dintr-un nume, inainte de comparatii.

    CONCEPT 1 (lectia 12): prefixul "_" arata ca functia e un detaliu
    de implementare intern al modulului prezenta.py, nu parte din
    interfata publica (nu apare in __all__).
    """
    return nume.strip().lower()


def inregistreaza_prezenta(nume_jucatori_sositi):
    """
    Primeste o lista de nume (posibil cu duplicate) si returneaza
    un set cu prezentele unice la antrenament.

    Parametri:
        nume_jucatori_sositi (list): lista numelor jucatorilor care
            au ajuns la antrenament, in ordinea sosirii

    Returneaza:
        set: multimea jucatorilor prezenti, fara duplicate
    """
    prezenti = set()  # set - fiecare nume apare o singura data

    index = 0
    # structura WHILE: procesam lista de sosiri pe rand
    while index < len(nume_jucatori_sositi):
        nume_curent = _normalizeaza_nume(nume_jucatori_sositi[index])
        if nume_curent not in prezenti:  # structura IF
            prezenti.add(nume_curent)
        index += 1

    return prezenti


def jucatori_absenti(lot, prezenti):
    """
    Determina jucatorii din lot care nu apar in setul de prezenti.

    Parametri:
        lot (list): lista de dictionare cu jucatori
        prezenti (set): multimea numelor jucatorilor prezenti

    Returneaza:
        list: numele jucatorilor absenti
    """
    absenti = []
    for jucator in lot:
        if _normalizeaza_nume(jucator["nume"]) not in prezenti:
            absenti.append(jucator["nume"])
    return absenti
