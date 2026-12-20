# Les niveaux

Chaque cadran reçoit un niveau d'intensité, rapporté à la taille de l'ensemble posé, parce que les programmes n'ont pas tous la même granularité.

| niveau | nom | ce qu'il demande |
| --- | --- | --- |
| 0 | vide | aucune mesure relevée |
| 1 | présent | une ou deux mesures |
| 2 | nourri | trois mesures ou plus, ou une ou deux mesures structurantes |
| 3 | dominant | au moins 8 % des mesures de l'ensemble et au moins quatre mesures |

Une ou deux mesures ne donnent « nourri » que si elles structurent l'ensemble : une mesure dont le reste dépend, ou que son auteur présente comme centrale. Les mesures hors carte ne comptent pas dans le total.

Le moteur (`moteur/grille.py`) applique cette règle ; la colonne `structurante` du fichier de pose dit quelles mesures structurent.

Un point fragile, à garder en tête : le niveau « dominant » est celui sur lequel des lecteurs différents s'accordent le moins. Sa règle chiffrée est récente et pourra bouger ; chaque changement sera daté dans [`../JOURNAL.md`](../JOURNAL.md).
