#!/usr/bin/env python3
"""combiner_notes.py (Exercice 5) : pré-agrège localement (somme, effectif).
Entrée ET sortie au même format : matiere<TAB>somme<TAB>effectif.
Le combiner ne calcule PAS la moyenne : la moyenne des moyennes != moyenne globale."""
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
            print(f"{courante}\t{somme}\t{nb}")
        courante, somme, nb = matiere, valeur, n

if courante is not None:
    print(f"{courante}\t{somme}\t{nb}")
