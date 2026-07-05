# Tema 9 - Rugby Manager (concepte lecția 12 aplicate)

## Cele 2 concepte aplicate (lecția 12)

### 1. Convenția de denumire cu underscore (`_nume`)

Fiecare modul din `rugby_manager` are acum cel puțin o funcție internă,
marcată cu prefixul `_` (ex. `_valideaza_varsta` în `jucatori.py`,
`_normalizeaza_nume` în `prezenta.py`, `_suma_varste` în `statistici.py`).
Prefixul arată, prin convenție, că funcția este un detaliu de
implementare intern al modulului și nu face parte din interfața publică.

### 2. `__all__` - controlul exporturilor la wildcard import

Fiecare modul definește explicit `__all__`, o listă cu numele care se
exportă atunci când cineva folosește `from modul import *`. Funcțiile
cu underscore NU apar în `__all__`, deci rămân ascunse la un astfel
de import - exact comportamentul demonstrat în `demo_concepte.py`.

Vezi `demo_concepte.py` pentru o demonstrație rulabilă a ambelor
concepte, folosind chiar modulele proiectului.

```bash
python3 demo_concepte.py
```

---

# Tema 8 - Rugby Manager (proiect structurat)

## Structura proiectului

```
tema8_proiect/
├── main.py                      # punctul de intrare
├── README.md
└── rugby_manager/                # pachet Python
    ├── __init__.py
    ├── jucatori.py                # gestionare lot de jucatori
    ├── prezenta.py                # prezenta la antrenamente
    └── statistici.py              # statistici echipa
```

## Cerinte acoperite

| # | Cerinta | Unde |
|---|---------|------|
| 2 | Structurare in pachete/module | pachetul `rugby_manager` cu 3 module + `main.py` |
| 3 | Tipuri de date (min. 2) | `string` (nume, post), `int` (varsta), `float` (media_varsta), `bool` (activ) |
| 4 | Structuri de control (min. 2) | `IF` (post_valid, verificare posturi), `FOR` (afiseaza_lot, media_varsta), `WHILE` (inregistreaza_prezenta) |
| 5 | Structuri de date (min. 2) | `list` (lot_jucatori), `dict` (jucator), `tuple` (POSTURI_VALIDE), `set` (prezenti) |
| 6 | Docstring + comentariu | docstring de modul si de functie in toate fisierele; comentarii inline unde e relevant |

## Rulare

```bash
python3 main.py
```

## Pasi Git pentru submisie

```bash
git init
git add .
git commit -m "Initial commit - Rugby Manager"
git remote add origin <URL-ul noului tau repository>
git branch -M main
git push -u origin main
```
