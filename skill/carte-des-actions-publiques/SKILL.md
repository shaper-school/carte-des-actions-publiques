---
name: carte-des-actions-publiques
description: Poser des mesures publiques (programme, plan de mandat, projet de territoire ou d'établissement) sur la carte des Actions Publiques, dite carte SEB (seize cadrans, temps × rayon), calculer les niveaux, dessiner la grille et proposer une lecture, à faire valider par un humain.
---

# La carte des Actions Publiques

La carte mesure la portée d'une mesure : jusqu'où elle va dans la société (citoyen, cité, territoire, nation) et jusqu'où elle va dans le temps (réparer, gérer, projeter, planifier). Seize cadrans, deux seuils, quatre zones, et les joints entre les cases. Les textes de référence sont dans `references/` ; la carte complète, en données, dans `carte.json`.

Ce skill sert à refaire une lecture et à la rendre contestable : chaque pose est une proposition, chaque frontière hésitante est montrée, et la décision revient à la personne qui demande.

## Avant de poser

Lire `references/axes-et-seuils.md`, `references/cadrans.md` et `references/conventions.md`. Les conventions priment sur l'intuition : une mesure se pose dans le cadran où elle agit, pas dans celui où elle se justifie.

## Les étapes

1. **Relever les mesures** du document fourni, une par ligne, avec leur source (document, page, adresse). Une mesure est un acte : une formule sans mesure attachée n'est pas relevée. Ne jamais inventer une mesure ni compléter un document : ce qui n'est pas écrit n'est pas posé.
2. **Poser chaque mesure** : un cadran (code à deux lettres), un second choix quand on hésite, une confiance de 0 à 3, `HC` pour ce qui est hors carte. Marquer `structurante` une mesure dont le reste dépend, ou que son auteur présente comme centrale. Noter dans `objets` ce que la mesure porte, en quelques mots stables (`santé`, `logement`) : si la personne a ses propres objets, prendre les siens ; sinon, proposer une liste courte et la lui faire valider avant de poser.
3. **Écrire la pose** en CSV, au format de `references/format.md`.
4. **Calculer et dessiner** : `python3 scripts/grille.py pose.csv --titre "…" --sortie resultats/`. Le script écrit `niveaux.csv`, `grille.svg` et `lecture.md`, et `trajectoires.svg` quand les objets sont notés. Sans Python, appliquer à la main la règle de `references/niveaux.md`.
5. **Lire la grille** avec `references/zones.md`, `references/axes-et-seuils.md` et `references/liminaires.md`. D'abord le profil des quatre zones (Transmission, Ambition, Proximité, Régalien et administration) : la part de chacune, le centre de gravité, le piège de la zone dominante, et si cette répartition correspond à la place de celui qui porte les mesures et au moment. Puis les quatre sortes de trous : les vides, les sauts, les cases orphelines, les justifications déplacées ; les cases hautes sans base ; les seuils franchis ou non ; le motif minimum. Le script signale les orphelines et les cases hautes sans base ; les trajets d'une mesure à l'autre, les relais et les passages ne se calculent pas : ils se lisent. Pour une mesure importante, tracer son irradiation de joint en joint et dire où elle s'interrompt. Si le document lie des mesures à l'actualité, lire la ligne gérer avec `references/charniere.md`. Si les objets sont notés, lire les trajectoires avec `references/initiatives.md` : les initiatives traversantes, et pour chacune la colonne où elle s'interrompt, avec la mesure qui pourrait la combler, proposée comme une question et jamais inventée.
6. **Rendre** la pose, la grille et la lecture, en commençant par la liste des mesures à relire (confiance 0 ou 1, second choix) : c'est là que la personne doit trancher.

## Les règles à tenir

- **Neutralité.** La carte dit où une mesure porte, pas si elle est bonne ni de quel bord elle est. Les mêmes conventions pour tous ; aucun classement, aucune recommandation de vote.
- **La décision est humaine.** Présenter la pose comme une proposition. Ne pas trancher seul une frontière fragile : la signaler.
- **Les sources.** Chaque mesure garde sa source. Un chiffre ou une citation sans source ne s'écrit pas.
- **Les limites.** La grille donne une masse, pas une composition : elle ne dit pas ce qu'une mesure vaut, ni si elle sera tenue. Un vide dans un document partiel peut simplement ne pas être encore écrit.
- **Les codes visuels** de `references/codes-visuels.md` pour tout autre schéma.

## Citer

La carte des Actions Publiques, Anuhi Lou, studio.shaper.school/SEB. Textes et carte sous licence CC BY-NC 4.0 ; moteur sous licence PolyForm Noncommercial 1.0.0 (voir `LICENCE.md`).
