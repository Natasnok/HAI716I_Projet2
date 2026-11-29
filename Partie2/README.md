# HAI716I - Projet 2 - Partie2 : THOMAS Lucas

## Lancement

```bash
python3 ./Partie2/main.py False 0 300 100 500 1 0 0 123456
```

Les arguments sont, dans l’ordre:
1) "True" pour afficher les logs, "False" pour afficher seulement le résumé
2) la règle : "0" pour PlusForteRécompenseCumulée, "1" pour MajoritéSimple, "2" pour PoissonRouge, "3" pour ChangeRandomSiEchec
3) le nombre de tours maximum par partie
4) le nombre de joueurs
5) le nombre de parties par répétition
6) le nombre de répétitions
7) la matrice : "0" pour 1 si égalité et 0 sinon, "1" pour 2 si égalité avec bleu, 1 avec rouge et 0 sinon
8) le pourcentage de têtus : "0.05" pour 5 %
9) la seed, si vide elle sera randomisée

## Jeu de base

Avec les deux règles du cours:

### Plus forte récompense cumulée

```bash
python3 ./Partie2/main.py False 0 300 100 500 1 0 0 123456
```

### Majorité simple

```bash
python3 ./Partie2/main.py False 1 1000 10 500 1 0 0 123456 
```

Pour voir combien de fois chaque couleur l’emporte, mettre "True" en premier argument.

## Jeu avec les nouvelles règles

Avec les deux nouvelles règles:

### PoissonRouge

```bash
python3 ./Partie2/main.py False 2 300 100 500 1 0 0 123456
```

### ChangeRandomSiEchec

Cette règle est lente, il faut plus de tours:

```bash
python3 ./Partie2/main.py False 3 3000 100 500 1 0 0 123456
```

## Modifications du jeu

Avec la plus forte récompense cumulée:

### Avec 5 % de têtus

```bash
python3 ./Partie2/main.py False 0 300 100 500 1 0 0.05 123456
```

### Gains asymétriques

```bash
python3 ./Partie2/main.py False 0 300 100 500 1 1 0 123456
```
