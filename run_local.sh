#!/usr/bin/env bash
# Teste tous les exercices en local, sans Hadoop : cat | mapper | sort | reducer
set -e
cd "$(dirname "$0")/../src"
D=../data

echo "=== Ex. 2 : WordCount ===";         cat $D/poeme.txt  | ./mapper.py        | sort | ./reducer.py
echo "=== Ex. 3 : CA par ville ===";      cat $D/ventes.csv | ./mapper_ventes.py | sort | ./reducer_ventes.py
echo "=== Ex. 4 : temperature max ===";   cat $D/meteo.txt  | ./mapper_meteo.py  | sort | ./reducer_meteo.py
echo "=== Ex. 5 : moyenne (combiner) ==="; cat $D/notes.csv | ./mapper_notes.py  | sort | ./combiner_notes.py | ./reducer_notes.py
echo "=== Ex. 6 : index inverse ==="
for f in doc1.txt doc2.txt doc3.txt; do
  mapreduce_map_input_file=/user/hadoop/tp/docs/$f ./mapper_index.py < $D/$f
done | sort | ./reducer_index.py
