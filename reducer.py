#!/usr/bin/env python3
"""reducer.py : additionne les compteurs de chaque mot.
Les lignes arrivent triées par clé : les mêmes mots sont consécutifs."""
import sys

mot_courant = None
total = 0

for ligne in sys.stdin:
    mot, valeur = ligne.rstrip("\n").split("\t", 1)
    try:
        valeur = int(valeur)
    except ValueError:
        continue                      # ligne mal formée : on l'ignore

    if mot == mot_courant:
        total += valeur
    else:
        if mot_courant is not None:
            print(f"{mot_courant}\t{total}")
        mot_courant = mot
        total = valeur

# ne pas oublier le dernier mot !
if mot_courant is not None:
    print(f"{mot_courant}\t{total}")
