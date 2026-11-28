#!/usr/bin/env python3
"""reducer_index.py (Exercice 6) : pour chaque mot, la liste (sans doublon) des fichiers."""
import sys

mot_courant, fichiers = None, set()

for ligne in sys.stdin:
    mot, fichier = ligne.rstrip("\n").split("\t", 1)
    if mot == mot_courant:
        fichiers.add(fichier)
    else:
        if mot_courant is not None:
            print(f"{mot_courant}\t{', '.join(sorted(fichiers))}")
        mot_courant, fichiers = mot, {fichier}

if mot_courant is not None:
    print(f"{mot_courant}\t{', '.join(sorted(fichiers))}")
