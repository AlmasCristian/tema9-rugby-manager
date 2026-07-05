"""
main.py

Punctul de intrare al proiectului "Rugby Manager". Foloseste modulele
din pachetul rugby_manager pentru a:
    1. construi lotul de jucatori
    2. inregistra prezenta la un antrenament
    3. calcula statistici simple despre echipa

Tipuri de date folosite: string, integer, float, boolean.
Structuri de control folosite: IF, FOR, WHILE.
Structuri de date folosite: lista, dictionar, tuplu, set.
"""

from rugby_manager import jucatori
from rugby_manager import prezenta
from rugby_manager import statistici


def main():
    """Functia principala care ruleaza scenariul complet de test."""

    # --- 1. Construim lotul de jucatori (lista de dictionare) ---
    jucatori.adauga_jucator("Ionescu Andrei", 24, "Fundas", activ=True)
    jucatori.adauga_jucator("Popescu Mihai", 21, "Pilier", activ=True)
    jucatori.adauga_jucator("Georgescu Radu", 28, "Talonier", activ=False)
    jucatori.adauga_jucator("Dumitrescu Vlad", 19, "Aripa", activ=True)

    jucatori.afiseaza_lot(jucatori.lot_jucatori)

    # --- 2. Verificam posturile jucatorilor (tuplu + IF) ---
    print("\n--- Verificare posturi ---")
    for jucator_curent in jucatori.lot_jucatori:
        post = jucator_curent["post"]
        if statistici.post_valid(post):
            print(f"{jucator_curent['nume']}: post valid ({post})")
        else:
            print(f"{jucator_curent['nume']}: post NECUNOSCUT ({post})")

    # --- 3. Inregistram prezenta la antrenament (set + WHILE) ---
    sosiri = [
        "Ionescu Andrei",
        "Popescu Mihai",
        "Ionescu Andrei",  # ajunge de doua ori in lista, dar conteaza o data
        "Dumitrescu Vlad",
    ]
    prezenti = prezenta.inregistreaza_prezenta(sosiri)
    print(f"\nJucatori prezenti la antrenament ({len(prezenti)}): {prezenti}")

    absenti = prezenta.jucatori_absenti(jucatori.lot_jucatori, prezenti)
    print(f"Jucatori absenti: {absenti}")

    # --- 4. Statistici echipa (float) ---
    medie = statistici.media_varsta(jucatori.lot_jucatori)
    print(f"\nMedia de varsta a lotului: {medie:.1f} ani")


if __name__ == "__main__":
    main()
