# Le format des fichiers

Le fichier de pose est un tableau CSV, une mesure par ligne. Un tableur l'écrit très bien : enregistrez au format CSV (UTF-8). La virgule et le point-virgule sont acceptés comme séparateurs.

| colonne | obligatoire | contenu |
| --- | --- | --- |
| `id` | non | un identifiant court : le préfixe de l'ensemble et un numéro (`CAN-01`) |
| `mesure` | non, mais utile | la mesure, en une ligne |
| `cadran` | oui | le code (`Tr`), le verbe (`Transmettre`, avec ou sans accent) ou `HC` pour hors carte |
| `second_choix` | non | un autre cadran possible, quand on hésite |
| `confiance` | non | de 0 (doute fort) à 3 (sûr) |
| `structurante` | non | `oui` si la mesure structure l'ensemble (voir [les niveaux](../carte/niveaux.md)) |
| `source` | non | d'où vient la mesure : document, page, adresse |

Un modèle vide : [`modele-pose.csv`](modele-pose.csv).

Le moteur écrit trois fichiers : `niveaux.csv` (le niveau de chaque cadran et son nombre de mesures), `grille.svg` (la grille, aux codes visuels communs) et `lecture.md` (les zones, les vides, les seuils, le motif minimum et les mesures à relire).

Les codes des seize cadrans :

| | citoyen | cité | territoire | nation |
| --- | --- | --- | --- | --- |
| planifier | Tr Transmettre | Cu Cultiver | Re Régénérer | Fo Fonder |
| projeter | Em Émanciper | Fe Fédérer | De Développer | Rf Réformer |
| gérer | As Assurer | Rg Réguler | Ad Administrer | Ga Garantir |
| réparer | Se Secourir | Rc Réconcilier | Rh Réhabiliter | Rn Reconnaître |
