#!/usr/bin/env python3
"""reducer_notes.py (Exercice 5) : moyenne par matière = somme totale / effectif total."""
import sys

courante, somme, nb = None, 0.0, 0

for ligne in sys.stdin:
    matiere, valeur, n = ligne.rstrip("\n").split("\t")
    valeur, n = float(valeur), int(n)
    if matiere == courante:
        somme += valeur
        nb += n
    else:
        if courante is not None:
            print(f"{courante}\t{somme / nb:.2f}")
        courante, somme, nb = matiere, valeur, n

if courante is not None:
    print(f"{courante}\t{somme / nb:.2f}")
