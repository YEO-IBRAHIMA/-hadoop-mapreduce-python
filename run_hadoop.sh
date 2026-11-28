#!/usr/bin/env bash
# Lance les 5 exercices sur le cluster Hadoop (HDFS et YARN doivent tourner : jps).
# Usage : bash scripts/run_hadoop.sh   (depuis la racine du depot)
set -e
cd "$(dirname "$0")/.."
JAR=$HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-3.3.6.jar
H=/user/hadoop/tp

run() {  # run <nom> <input> <fichiers> <mapper> <reducer> [combiner]
  local out=$H/output_$1
  hdfs dfs -rm -r -f "$out" >/dev/null
  local comb=()
  [ -n "$6" ] && comb=(-combiner "python3 $6")
  hadoop jar "$JAR" -files "$3" -mapper "python3 $4" "${comb[@]}" -reducer "python3 $5" \
    -input "$2" -output "$out" 2>&1 | grep -E "completed successfully|ERROR"
  echo "--- $1"; hdfs dfs -cat "$out/part-00000"
}

for d in input ventes meteo notes docs; do hdfs dfs -mkdir -p $H/$d; done
hdfs dfs -put -f data/poeme.txt                      $H/input/
hdfs dfs -put -f data/ventes.csv                     $H/ventes/
hdfs dfs -put -f data/meteo.txt                      $H/meteo/
hdfs dfs -put -f data/notes.csv                      $H/notes/
hdfs dfs -put -f data/doc1.txt data/doc2.txt data/doc3.txt $H/docs/

cd src
run wordcount $H/input  mapper.py,reducer.py                       mapper.py        reducer.py        reducer.py
run ventes    $H/ventes mapper_ventes.py,reducer_ventes.py         mapper_ventes.py reducer_ventes.py
run meteo     $H/meteo  mapper_meteo.py,reducer_meteo.py           mapper_meteo.py  reducer_meteo.py
run notes     $H/notes  mapper_notes.py,combiner_notes.py,reducer_notes.py mapper_notes.py reducer_notes.py combiner_notes.py
run index     $H/docs   mapper_index.py,reducer_index.py           mapper_index.py  reducer_index.py
