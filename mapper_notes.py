#!/usr/bin/env python3
"""mapper_notes.py (Exercice 5) : émet matiere<TAB>note<TAB>1."""
import sys

for ligne in sys.stdin:
    ligne = ligne.strip()
    if not ligne or ligne.startswith("etudiant"):   # ignorer l'en-tête
        continue
    champs = ligne.split(",")
    if len(champs) != 3:
        continue
    _etudiant, matiere, note = champs
    try:
        float(note)
    except ValueError:
        continue
    print(f"{matiere}\t{note}\t1")
