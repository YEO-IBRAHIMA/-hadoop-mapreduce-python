# Hadoop et MapReduce avec Python

Travaux pratiques : installation de Hadoop 3.3.6 en mode pseudo-distribué sous Ubuntu (WSL2), manipulation de HDFS et programmes MapReduce écrits en Python avec **Hadoop Streaming**.

**Auteur :** YEO GNENAKAN IBRAHIMA, Licence Informatique, Université Félix Houphouët-Boigny (UFHB), Abidjan
**Date :** novembre 2026

## Contenu du dépôt

```
hadoop-mapreduce-python/
├── src/        mappers, reducers et combiner en Python
├── data/       jeux de données de test
├── scripts/    run_local.sh (sans Hadoop) et run_hadoop.sh (sur le cluster)
└── docs/       compte rendu du TP (Word)
```

## Les exercices

| Exercice | Programme | Clé → valeur | Résultat attendu |
|---|---|---|---|
| 2. WordCount | `mapper.py`, `reducer.py` | mot → 1 | `le` = 6, `chat` = 2, `chien` = 2 |
| 3. Chiffre d'affaires | `mapper_ventes.py`, `reducer_ventes.py` | ville → quantité × prix | Abidjan 910 000 (3 ventes) |
| 4. Température max | `mapper_meteo.py`, `reducer_meteo.py` | année → température | 2024 : 35.0, 2025 : 36.1 |
| 5. Moyenne des notes | `mapper_notes.py`, `combiner_notes.py`, `reducer_notes.py` | matière → (note, 1) | Maths 12.25, Python 14.25, Réseaux 11.67 |
| 6. Index inversé | `mapper_index.py`, `reducer_index.py` | mot → nom du fichier | `chat` : doc1.txt, doc3.txt |

### Le principe

Hadoop Streaming lance chaque script comme un programme qui lit l'entrée standard et écrit `clé<TAB>valeur` sur la sortie standard. Entre le mapper et le reducer, Hadoop trie les paires par clé : les lignes d'une même clé arrivent donc consécutives, et le reducer n'a besoin que de la clé courante et d'un accumulateur.

### Le piège du combiner (exercice 5)

La moyenne des moyennes n'est pas la moyenne globale : pour les notes `10, 12` et `20`, on obtient 15,5 au lieu de 14. Le mapper émet donc `matiere<TAB>note<TAB>1`, le combiner additionne seulement les sommes et les effectifs, et **seul le reducer final divise**.

### Effet du combiner sur le WordCount

Mesuré sur un texte de 179 Ko (25 018 mots) :

| | Sans combiner | Avec combiner |
|---|---|---|
| Map output records | 27 022 | 27 022 |
| Reduce input records | 27 022 | 2 894 |

Le reducer reçoit environ 9 fois moins de paires, donc moins de données transitent par le réseau pendant le Shuffle.

## Utilisation

### 1. Tester sans Hadoop

Il suffit de Python 3 :

```bash
git clone https://github.com/YEO-IBRAHIMA/hadoop-mapreduce-python.git
cd hadoop-mapreduce-python
bash scripts/run_local.sh
```

Chaque exercice s'exécute avec le schéma `cat données | mapper | sort | reducer`, où `sort` joue le rôle du Shuffle & Sort de Hadoop.

### 2. Lancer sur un cluster Hadoop

Prérequis : Hadoop 3.3.x en marche (la commande `jps` doit lister NameNode, DataNode, SecondaryNameNode, ResourceManager et NodeManager), Python 3 sur le nœud, et `HADOOP_HOME` défini.

```bash
bash scripts/run_hadoop.sh
```

Ou à la main, par exemple pour le WordCount :

```bash
hdfs dfs -mkdir -p /user/hadoop/tp/input
hdfs dfs -put data/poeme.txt /user/hadoop/tp/input/

cd src
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-3.3.6.jar \
  -files mapper.py,reducer.py \
  -mapper "python3 mapper.py" \
  -combiner "python3 reducer.py" \
  -reducer "python3 reducer.py" \
  -input /user/hadoop/tp/input \
  -output /user/hadoop/tp/output_wordcount

hdfs dfs -cat /user/hadoop/tp/output_wordcount/part-00000
```

Plusieurs reducers : ajouter `-D mapreduce.job.reduces=3` **juste après le `.jar`**.

Un job échoue si son dossier de sortie existe déjà : le supprimer avec `hdfs dfs -rm -r <dossier>`.

## Environnement utilisé

- Windows avec WSL2, Ubuntu 22.04
- OpenJDK 11
- Apache Hadoop 3.3.6, mode pseudo-distribué
- Python 3.10

## Rapport

Le compte rendu complet (installation, captures d'écran, code commenté, réponses aux questions) est dans [`docs/Compte_rendu_TP_Hadoop.docx`](docs/Compte_rendu_TP_Hadoop.docx).
