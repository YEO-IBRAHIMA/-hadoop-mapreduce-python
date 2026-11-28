#!/usr/bin/env python3
"""mapper_meteo.py (Exercice 4) : émet (annee, temperature) pour chaque mesure."""
import sys

for ligne in sys.stdin:
    champs = ligne.strip().split(",")
    if len(champs) != 3:
        continue
    annee, _station, temperature = champs
    try:
        float(temperature)
    except ValueError:
        continue
    print(f"{annee}\t{temperature}")
