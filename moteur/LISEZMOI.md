# Le moteur de grille

Un seul fichier, `grille.py`, sans dépendance : Python 3.8 ou plus suffit (il est déjà installé sur un Mac récent ; sinon, python.org).

## Dessiner une grille à partir d'une pose

```
python3 moteur/grille.py exemples/canton-sans-medecin/pose.csv --titre "Un canton sans médecin" --sortie resultats/
```

Il écrit dans le dossier `resultats/` :

- `niveaux.csv` : le niveau de chaque cadran et son nombre de mesures ;
- `grille.svg` : la grille, aux codes visuels communs, à ouvrir dans un navigateur ;
- `lecture.md` : les zones, les vides, les seuils, le motif minimum et les mesures à relire.

Le format du fichier de pose est décrit dans [`../protocole/format.md`](../protocole/format.md).

## Dessiner la grille vierge

```
python3 moteur/grille.py --vierge --sortie grille-vierge/
```

## Ce que le moteur ne fait pas

Il ne pose pas les mesures : la pose est un acte de lecture, fait par quelqu'un, avec les conventions. Il ne lit pas les trajets d'une mesure à l'autre : il signale les colonnes sautées, pas les diagonales.
