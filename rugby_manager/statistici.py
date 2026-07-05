"""
Modulul statistici.py

Calculeaza statistici simple despre lotul de jucatori: media de
varsta si validarea posturilor de joc fata de o lista fixa (tuplu)
de posturi acceptate in rugby.
"""

# CONCEPT 2 (lectia 12): __all__ - exportam explicit doar API-ul public.
__all__ = ["POSTURI_VALIDE", "media_varsta", "post_valid"]

# Tuplu - posturile de joc sunt fixe, nu se modifica in timpul rularii
POSTURI_VALIDE = (
    "Pilier", "Talonier", "Al doilea rand", "Flanker", "Numar 8",
    "Mijlocas la gramada", "Mijlocas la deschidere", "Centru",
    "Aripa", "Fundas",
)


def _suma_varste(lot):
    """
    Functie interna (privata) - insumeaza varstele jucatorilor din lot.

    CONCEPT 1 (lectia 12): prefixul "_" arata ca aceasta e o functie
    ajutatoare, folosita doar in interiorul modulului de catre
    media_varsta(); nu apare in __all__ si nu e gandita sa fie
    apelata direct din alte module.
    """
    total = 0
    for jucator in lot:  # structura FOR
        total += jucator["varsta"]
    return total


def media_varsta(lot):
    """
    Calculeaza media de varsta a jucatorilor din lot.

    Parametri:
        lot (list): lista de dictionare cu jucatori

    Returneaza:
        float: media de varsta (0.0 daca lotul este gol)
    """
    if not lot:
        return 0.0

    medie = _suma_varste(lot) / len(lot)  # rezultat float
    return medie


def post_valid(post):
    """
    Verifica daca un post de joc este valid (exista in tuplul
    POSTURI_VALIDE).

    Parametri:
        post (str): postul de verificat

    Returneaza:
        bool: True daca postul este valid, False altfel
    """
    return post in POSTURI_VALIDE
