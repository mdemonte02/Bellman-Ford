# Algorithme de Bellman-Ford

Troisième livrable du cours de mathématiques appliquées à l'informatique.

## Objectif

Calculer les plus courts chemins depuis un sommet source dans un graphe orienté et pondéré.

Le programme accepte les poids négatifs et détecte les cycles de poids négatif accessibles depuis la source.

## Fonctionnement

Les distances sont initialisées à l'infini, sauf celle du sommet source qui vaut 0.

Les arêtes sont parcourues au maximum V - 1 fois afin d'améliorer les distances. Si aucune distance ne change, la boucle s'arrête.

Une dernière vérification permet de détecter les cycles négatifs.

Les chemins sont reconstruits à partir des prédécesseurs.

## Utilisation

Le projet est réalisé en Python sans bibliothèque externe.

    python main.py graphs/graphe_simple.txt

Pour choisir un sommet source :

    python main.py graphs/graphe_simple.txt B

Si aucun sommet n'est précisé, le premier sommet du fichier est utilisé.

## Format du fichier

Chaque ligne contient un sommet de départ, un sommet d'arrivée et un poids.

    A B 4
    A C 2
    B C -3

Les poids peuvent être entiers ou décimaux.

Un sommet isolé peut être représenté par une boucle de poids nul.

## Exemple

    python main.py graphs/graphe_negatif.txt A

Résultat :

    Vers B : distance = 4, chemin : A -> B
    Vers C : distance = 1, chemin : A -> B -> C
    Vers D : distance = 4, chemin : A -> B -> C -> D

## Fichiers

- main.py : lancement et affichage
- graph.py : lecture du graphe
- bellman_ford.py : algorithme et reconstruction
- tests.py : tests automatiques
- graphs/ : exemples de graphes

## Complexité

Complexité temporelle de Bellman-Ford : O(V × E).

V représente le nombre de sommets et E le nombre d'arêtes.

## Tests

    python tests.py

Matéo Demonte
