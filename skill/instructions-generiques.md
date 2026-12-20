# La carte des Actions Publiques : instructions en un seul fichier

Ce fichier reprend le skill `carte-des-actions-publiques` et ses textes de référence en un seul document, pour les outils qui ne lisent pas les skills. Le moteur de grille n'y est pas : les niveaux se calculent à la main, avec la règle du fichier « Les niveaux » ci-dessous.

Licence : CC BY-NC 4.0, Anuhi Lou, studio.shaper.school/SEB.

---

# La carte des Actions Publiques

La carte mesure la portée d'une mesure : jusqu'où elle va dans la société (citoyen, cité, territoire, nation) et jusqu'où elle va dans le temps (réparer, gérer, projeter, planifier). Seize cadrans, deux seuils, quatre zones, et les joints entre les cases. Les textes de référence sont dans `references/` ; la carte complète, en données, dans `carte.json`.

Ce skill sert à refaire une lecture et à la rendre contestable : chaque pose est une proposition, chaque frontière hésitante est montrée, et la décision revient à la personne qui demande.

## Avant de poser

Lire la section « Deux axes, deux seuils, une règle », la section « Les seize cadrans » et la section « Les conventions de pose ». Les conventions priment sur l'intuition : une mesure se pose dans le cadran où elle agit, pas dans celui où elle se justifie.

## Les étapes

1. **Relever les mesures** du document fourni, une par ligne, avec leur source (document, page, adresse). Une mesure est un acte : une formule sans mesure attachée n'est pas relevée. Ne jamais inventer une mesure ni compléter un document : ce qui n'est pas écrit n'est pas posé.
2. **Poser chaque mesure** : un cadran (code à deux lettres), un second choix quand on hésite, une confiance de 0 à 3, `HC` pour ce qui est hors carte. Marquer `structurante` une mesure dont le reste dépend, ou que son auteur présente comme centrale. Noter dans `objets` ce que la mesure porte, en quelques mots stables (`santé`, `logement`) : si la personne a ses propres objets, prendre les siens ; sinon, proposer une liste courte et la lui faire valider avant de poser.
3. **Écrire la pose** en CSV, au format de la section « Le format des fichiers ».
4. **Calculer et dessiner** : `python3 scripts/grille.py pose.csv --titre "…" --sortie resultats/`. Le script écrit `niveaux.csv`, `grille.svg` et `lecture.md`, et `trajectoires.svg` quand les objets sont notés. Sans Python, appliquer à la main la règle de la section « Les niveaux ».
5. **Lire la grille** avec la section « Les quatre zones », la section « Deux axes, deux seuils, une règle » et la section « Les espaces liminaires ». D'abord le profil des quatre zones (Transmission, Ambition, Proximité, Régalien et administration) : la part de chacune, le centre de gravité, le piège de la zone dominante, et si cette répartition correspond à la place de celui qui porte les mesures et au moment. Puis les quatre sortes de trous : les vides, les sauts, les cases orphelines, les justifications déplacées ; les cases hautes sans base ; les seuils franchis ou non ; le motif minimum. Le script signale les orphelines et les cases hautes sans base ; les trajets d'une mesure à l'autre, les relais et les passages ne se calculent pas : ils se lisent. Pour une mesure importante, tracer son irradiation de joint en joint et dire où elle s'interrompt. Si le document lie des mesures à l'actualité, lire la ligne gérer avec la section « La ligne gérer est une charnière ». Si les objets sont notés, lire les trajectoires avec la section « Les objets et les initiatives traversantes » : les initiatives traversantes, et pour chacune la colonne où elle s'interrompt, avec la mesure qui pourrait la combler, proposée comme une question et jamais inventée.
6. **Rendre** la pose, la grille et la lecture, en commençant par la liste des mesures à relire (confiance 0 ou 1, second choix) : c'est là que la personne doit trancher.

## Les règles à tenir

- **Neutralité.** La carte dit où une mesure porte, pas si elle est bonne ni de quel bord elle est. Les mêmes conventions pour tous ; aucun classement, aucune recommandation de vote.
- **La décision est humaine.** Présenter la pose comme une proposition. Ne pas trancher seul une frontière fragile : la signaler.
- **Les sources.** Chaque mesure garde sa source. Un chiffre ou une citation sans source ne s'écrit pas.
- **Les limites.** La grille donne une masse, pas une composition : elle ne dit pas ce qu'une mesure vaut, ni si elle sera tenue. Un vide dans un document partiel peut simplement ne pas être encore écrit.
- **Les codes visuels** de la section « Les codes visuels communs » pour tout autre schéma.

## Citer

La carte des Actions Publiques, Anuhi Lou, studio.shaper.school/SEB. Textes et carte sous licence CC BY-NC 4.0 ; moteur sous licence PolyForm Noncommercial 1.0.0 (voir `LICENCE.md`).

---

# Deux axes, deux seuils, une règle

**Une action publique a une portée.** La carte part de ce constat : une mesure va plus ou moins loin dans la société, et plus ou moins loin dans le temps. Cette portée est presque toujours plus courte que ce qu'on en dit, comme une réforme annoncée à la nation et pour les générations qui ne change rien pour personne cette année. Ou plus longue que ce qu'on en assume, comme une aide de guichet qui engage sans le dire une politique de trente ans. La carte sert à voir l'écart entre la portée déclarée et la portée réelle, puis à choisir celle qu'on assume.

## Les deux axes

**Le temps**, de bas en haut : réparer (ce qui est cassé, dû, injuste), gérer (faire tourner, le présent), projeter (trois à cinq ans, le mandat), planifier (pour les générations suivantes).

**Le rayon**, de gauche à droite : le citoyen (l'individu, la famille), la cité (les communautés, le bien commun), le territoire (régions et villes), la nation (le récit national, le projet de vie).

Les quatre temps sont aussi quatre légitimités : la justice pour réparer, la compétence pour gérer, le projet pour projeter, la responsabilité envers ceux qui ne sont pas nés pour planifier. Les quatre rayons sont des natures d'adresse plus que des tailles : au citoyen par un service, à la cité par ce qui lie, au territoire par des compétences et des budgets, à la nation par la loi et le récit.

## Les deux seuils

**Le seuil de génération**, entre projeter et planifier : agir pour ce qu'on ne verra pas aboutir. Il sépare ce qui rémunère électoralement de ce qui ne le fait pas ; un programme qui ne le franchit jamais est une gestion.

**Le seuil de l'institution**, entre la cité et le territoire : passer des gens qu'on rencontre aux institutions qu'on gouverne.

## La règle et le motif minimum

On ne saute pas une colonne : une mesure qui va du citoyen à la nation sans passer par la cité et le territoire n'a pas de portée, elle a une émotion. C'est la diagonale qui fait une loi d'un fait divers, et la carte est faite pour la rendre visible.

Une case ne tient que sur celle du dessous : on ne projette pas ce qu'on ne gère pas, on ne gère pas durablement ce qu'on n'a pas réparé. Une case haute sans base est une promesse sans fondation.

Le motif minimum d'un programme tient en trois conditions : au moins une case par colonne, pour qu'aucune couche de la société ne soit ignorée ; au moins une case au-dessus du seuil de génération, pour que le programme dise ce qu'il laisse ; aucun trajet diagonal sans ses cases intermédiaires. Trois conditions, pas seize cases. C'est la seule chose politique de la carte ; tout le reste est un relevé.

**Le renoncement.** Ne pas remplir les seize cases. Un programme qui peuple toute la grille ne tranche rien ; un vide nommé et assumé est un choix, un vide qu'on n'a pas vu est un trou.

## Lire une grille

**Le centre de gravité**, d'abord : la zone où pèse l'ensemble. Une grille qui pèse en bas à gauche porte de la proximité ; en haut à droite, une vision ; sur la diagonale, une indignation. Aucune n'est fausse. Mais chaque place visée a son propre centre de gravité, et l'écart entre les deux est le travail à faire.

**Les trous dans la raquette**, ensuite, de quatre sortes :

- **Les vides** : une colonne ou une ligne sans aucune case. Un renoncement, s'il est nommé ; un angle mort, sinon.
- **Les sauts** : deux cases éloignées reliées sans les cases du milieu.
- **Les orphelines** : une case peuplée sans voisine, sans relais vers le haut ni passage vers le côté. C'est souvent la mesure la plus populaire.
- **Les justifications déplacées** : une mesure qui occupe une case et se justifie dans une autre. Si le trajet entre les deux est continu, c'est une irradiation ; sinon, c'est un saut.

Ce qui se passe entre deux cases a son propre texte : [les espaces liminaires](liminaires.md). La ligne gérer, où l'actualité entre dans la grille, aussi : [la charnière](charniere.md).

**Les deux sens.** La grille se lit vers le haut pour élargir et pérenniser une idée née d'une indignation, vers le bas pour faire redescendre une vision générationnelle jusqu'à ce qu'on répare aujourd'hui.

**Ce qui reste hors carte**, enfin. L'Europe et le monde sont hors carte, sauf ce qui change l'appartenance du pays (voir les conventions), et c'est un choix à tenir. La machine d'une campagne aussi : le financement, les équipes, les assesseurs ne sont pas de l'action publique, et ce tri est déjà un premier service de la carte.


---

# Les quatre zones

La carte se lit aussi en quatre zones. Le seuil de l'institution sépare les personnes et les communautés, à gauche, des territoires et de la nation, à droite ; la ligne entre projeter et gérer sépare ce qui se projette et se planifie, en haut, de ce qui se gère et se répare, en bas. Chacune est un registre de l'action publique, avec sa légitimité, ses interlocuteurs et son moment. Les zones portent des noms, les cadrans des verbes : la Transmission est une zone de quatre cadrans, dont Transmettre n'est qu'un.

**La Proximité**, en bas à gauche : réparer et gérer, pour le citoyen et la cité. C'est le registre du vécu : le guichet, la rue, l'urgence, le lien abîmé. On y est jugé sur la présence et sur la preuve : est-ce que cela a changé quelque chose, pour moi, cette année ? Son piège : le guichet sans politique, le cas par cas qui épuise, mille dossiers traités et aucune règle changée.

**Le Régalien et l'administration**, en bas à droite : réparer et gérer, pour le territoire et la nation. C'est le registre de la machine publique : les budgets, la justice, la sécurité, les équipements, la dette. On y est jugé sur la compétence et la continuité : est-ce que cela tient, est-ce que c'est financé, qui le fait tourner ? Son piège : l'autorité sans projet, gérer le pays comme une entreprise.

**La Transmission**, en haut à gauche : projeter et planifier, pour le citoyen et la cité. C'est le registre de ce qu'on rend possible aux personnes et aux communautés : apprendre, s'émanciper, s'engager, partager une culture. On y est jugé sur la durée : qu'est-ce que nos enfants en garderont ? Son piège : la nostalgie, transmettre un passé au lieu de fonder un avenir.

**L'Ambition**, en haut à droite : projeter et planifier, pour le territoire et la nation. C'est le registre du récit : la réforme, l'aménagement, le climat, les institutions. C'est là que se forme l'imaginaire d'une nation et que se joue le récit fédérateur. On y est jugé sur le cap : où allons-nous, et pourquoi ensemble ? Son piège : le programme-horizon sans adresse, l'utopie qu'on vote et qu'on oublie.

**Ce qui circule entre elles.** Aucune zone ne suffit seule. Une Ambition qui ne redescend pas jusqu'à la Proximité reste un discours : la réforme annoncée qui ne change rien pour personne cette année. Une Proximité qui ne monte jamais vers l'Ambition reste une suite de réparations : on soigne, on ne guérit pas. Entre les deux, le Régalien et l'administration font tenir ce que l'Ambition promet, et la Transmission fait durer ce que la Proximité répare. Les deux diagonales sont les trajets les plus difficiles et les plus parlants. **Le fait divers** part d'un cas individuel, en bas à gauche, et devient une loi, en haut à droite, sans passer par la cité ni par le territoire : c'est le trajet que la règle interdit, et la carte est faite pour le rendre visible. Son piège : la loi de circonstance, l'émotion comme législateur. **L'héritage** fait le chemin inverse : une mémoire nationale, ce qu'un pays reconnaît de ses fautes et de ses résistances, qui se transmet dans une famille, le « plus jamais ça » qu'on apprend d'un grand-parent. C'est un trajet fécond, qui peut remonter vers un projet. Son piège : la posture, le passé qui tient lieu de programme. La règle « on ne saute pas une colonne » ne condamne aucune des deux diagonales : elle dit seulement qu'on ne les parcourt pas d'un bond.

![Les deux diagonales](figures/diagonales.svg)

**Une répartition qui dépend de la place.** La bonne répartition n'est pas la même pour tous. Un acteur local dont le poids est dans la Proximité fait exactement son travail : c'est là qu'on l'attend, et c'est là qu'il est irremplaçable. Une présidente d'association, un maire, une députée, un ministre n'ont pas la même carte, et c'est normal. Qui ambitionne la plus haute marche, en revanche, doit pouvoir tenir les quatre zones : porter un récit, en maîtriser la machine, le faire durer et le faire arriver jusqu'au guichet.

**Une répartition qui dépend du moment.** La répartition change aussi avec le calendrier. En campagne, il est normal que l'Ambition prime : c'est elle qui fabrique l'imaginaire d'une nation, le récit qui fédère. Dans les débats, la parole descend vers le Régalien et l'administration : chiffrer, financer, garantir, montrer qu'on sait faire tourner l'État. Sur le terrain, elle s'exprime en Proximité, au contact de ce qui est vécu. La zone de la Transmission, avec ses quatre cadrans, est souvent la moins dite en campagne ; c'est pourtant elle qui, des années plus tard, dira ce qu'un mandat a laissé.

Les pièges ne sont pas des reproches : chaque zone a le sien, et une carte bien tenue sait lequel elle risque. Les zones se dessinent sur la grille vierge : voir `../grille-vierge/`.


---

# Les espaces liminaires

Ce qui se passe entre deux cases décide si une action a une portée ou seulement une position. Une case peuplée ne dit rien de ce qui la relie aux autres : c'est le joint qui le dit. La carte en compte de deux familles, les relais entre deux temps et les passages entre deux rayons, et une troisième chose qui les traverse, l'irradiation d'une mesure.

![Les joints de la carte et l'irradiation d'une réforme](figures/liminaires.svg)

## Les relais, entre deux temps

**C, la consolidation**, entre réparer et gérer. Une chose réparée qu'on ne gère pas se recasse. La question : qui l'entretient, avec quel budget récurrent ? Sans réponse, la réparation reste un geste.

**M, l'impulsion**, entre gérer et projeter. C'est le seuil politique au sens strict : cesser de faire tourner pour changer quelque chose. La question : sur quelle base gérée s'appuie le projet ? Sans réponse, le projet reste une annonce.

**N, l'inscription**, entre projeter et planifier. C'est le seuil de génération : un projet de mandat qui ne s'inscrit dans rien meurt avec le mandat. La question : dans quoi s'inscrit-il, et qui le portera après nous ? Sans réponse, le projet reste une parenthèse.

## Les passages, entre deux rayons

**A, l'agrégation**, entre le citoyen et la cité. Plusieurs cas font une question commune. C'est le passage que le guichet ne fait jamais et que le fait divers saute. La question : combien de cas, et qu'ont-ils en commun ?

**I, l'institution**, entre la cité et le territoire. Un besoin commun devient une compétence, un budget, un équipement. C'est le seuil de l'institution, le passage qui se compte. La question : quelle institution le porte, et sous quelle compétence ?

**R, la représentation**, entre le territoire et la nation. Le territoire porté à la nation, et la loi redescendue vers lui, dans les deux sens. La question : que dit cette loi pour ce territoire ?

## L'irradiation d'une mesure

Une action ne reste jamais dans sa case. Une réforme a une adresse citoyenne (ce qu'elle change pour quelqu'un), une mise en œuvre territoriale (qui l'applique) et une inscription (ce qu'elle fonde). Son trajet sur la grille est son irradiation : trois cases au moins, reliées par les joints, jamais par-dessus.

L'irradiation va dans deux directions. Vers le bas et la gauche, la dépendance de base : ce qui doit exister pour que la case tienne. Vers le haut et la droite, la dépendance de sens : ce qui donne à la case sa raison d'être.

Tracer l'irradiation d'une mesure ne dit pas si elle est bonne. Cela transforme une position en trajet, et un trajet se discute : chaque case traversée ajoute une condition, qu'on peut tenir ou non.

## Trois relevés, une grille

La même grille se relève trois fois, et ce sont les joints qui changent de sens.

**Le constaté** dit ce qui existe. Les joints y sont des liens réels : entre deux cases peuplées, un relais, un passage, ou deux actions qui s'ignorent. La case orpheline est le premier trou.

**Le projeté** dit ce que le mandat fera. Les joints y sont des conditions : la case de base existe-t-elle dans le constaté ? Une case projetée sans base est une promesse sans fondation.

**Le souhaité** dit ce qu'on voudrait au-delà du mandat. Les joints y sont un chemin : de la case souhaitée à une case projetée, puis à une case constatée, sans interruption. Une case souhaitée sans chemin est un vœu.

Superposer les trois relevés fait apparaître les trous. Le premier diagnostic tient souvent dans l'écart d'échelle : le constaté se tient à la cité, le souhaité à la nation, et rien entre les deux.

## Relever deux fois

Une grille est une photographie. Relevée à l'ouverture et à la clôture d'un accompagnement, d'un projet ou d'un mandat, elle devient un mouvement : ce qui doit bouger, ce sont le plus souvent les colonnes du milieu et la ligne gérer.


---

# La ligne gérer est une charnière

Le présent est le seul temps de la grille qui touche les deux autres : ce qui casse y tombe, ce qui s'ouvre en part. Chaque case de la ligne gérer a deux bascules, vers le haut et vers le bas, et c'est souvent la même actualité qui peut produire l'une ou l'autre.

![Les quatre pivots de la ligne gérer](figures/charniere.svg)

## Les quatre pivots

**Assurer** tombe en Secourir quand le service ferme, quand une personne n'obtient plus ce qui lui est dû. Il monte en Émanciper quand ce qui est assuré devient une capacité : un parcours, une formation, une autonomie.

**Réguler** tombe en Réconcilier quand la tranquillité rompt, quand une communauté ne se parle plus. Il monte en Fédérer quand une règle du vivre ensemble devient un projet commun.

**Administrer** tombe en Réhabiliter quand un budget ne boucle plus, quand un équipement devient une friche. Il monte en Développer quand une gestion devient un plan de territoire.

**Garantir** tombe en Reconnaître quand l'État faillit et doit dire qu'il a failli. Il monte en Réformer quand une garantie est réécrite.

## Ce qui fait basculer

Le contexte et l'actualité : une crise, un scandale, une fenêtre. Mais une crise est une chose cassée pour l'un et une fenêtre pour l'autre. La ligne gérer est l'endroit où l'actualité entre dans la grille, et l'endroit où se voit le réflexe de celui qui la lit.

Quatre réflexes reviennent. Basculer avec l'actualité, dans le sens où elle pousse. Refuser de basculer, et tenir la ligne quoi qu'il arrive. Basculer toujours vers le bas, parce que toute actualité est une chose cassée. Basculer toujours vers le haut, parce que tout est une ouverture. Aucune de ces lectures n'est fausse ; chacune est un réflexe, et c'est le réflexe que la charnière rend visible.

## Qui agit sur la charnière

La ligne gérer appartient d'abord à ceux qui exécutent. Ceux qui font la loi ou qui contrôlent n'y agissent pas directement, et c'est pourtant la ligne qu'ils lisent le plus, parce que c'est là que les gens vivent l'action publique. Ils agissent sur le sens des pivots : par la loi qui reconnaît ce qui a cassé ou qui ouvre ce qui peut s'ouvrir, et par le contrôle. Leur place est au-dessus et au-dessous de la charnière, jamais dessus.

## La question à se poser

Dans ce que je gère, qu'est-ce qui est en train de basculer, et dans quel sens ? Et est-ce moi qui décide du sens, ou l'actualité ?


---

# Les objets et les initiatives traversantes

Une grille dit où un ensemble de mesures pèse. Elle ne dit pas si ces mesures se tiennent entre elles. On peut remplir beaucoup de cadrans avec des mesures qui s'ignorent, ou en remplir moins avec des initiatives qui traversent la carte, du guichet jusqu'à la loi, de la réparation jusqu'à ce qu'on laisse. Cette lecture cherche les secondes.

![Les trajectoires de l'exemple](figures/trajectoires-exemple.svg)

## Noter les objets

Un objet est ce qu'une mesure porte : la santé, le logement, l'eau, l'école, la mobilité. On le note dans la colonne `objets` du fichier de pose, en quelques mots ; une mesure peut porter plusieurs objets. Les objets sont libres : celui qui cartographie un plan de mandat, un projet de territoire ou une stratégie d'organisation choisit les siens. Deux précautions suffisent : écrire chaque objet toujours de la même façon, et en garder peu, sept ou huit au plus, pour que les trajectoires restent lisibles.

## Ce que le moteur en tire

Pour chaque objet, le moteur compte les mesures et les cadrans touchés, les colonnes et les temps couverts, et les colonnes sautées. Une **initiative traversante** est un objet qui porte au moins quatre mesures sur au moins trois cadrans. Le moteur retient les trois plus lourdes, en nombre de mesures : ce sont celles que l'auteur des mesures a lui-même chargées.

Une initiative traversante n'est pas une bonne initiative. Elle est une initiative qui se tient sur la carte. Un ensemble court en compte forcément moins ; c'est sa taille, pas sa qualité.

## Lire les trajectoires

Le schéma `trajectoires.svg` montre une grande matrice où tous les objets sont tracés ensemble, en gris clair, et une petite matrice par objet, en couleur. Un point est un cadran touché ; sa taille dit combien de mesures l'objet y pose. Le trait relie les cadrans d'une colonne à la suivante, de gauche à droite et de bas en haut. C'est une convention de dessin, pas un enchaînement voulu par l'auteur.

Quand un objet ne pose rien dans une colonne, **le trait s'interrompt**. On voit alors deux morceaux qui ne se tiennent pas. C'est la règle de la carte, on ne saute pas une colonne, rendue visible. Le morceau qui manque est souvent la mesure à écrire : une initiative qui va de la personne à la loi sans passer par la cité ni le territoire gagne à dire qui, entre les deux, la porte.

Les interruptions se lisent avec les [espaces liminaires](liminaires.md) : un trou dans la colonne cité est un passage d'agrégation qui manque, un trou dans la colonne territoire un passage d'institution.

## Un exemple : les six objets de la présidentielle 2027

Pour lire les vingt programmes de la présidentielle 2027, le studio retient six objets communs, les mêmes pour tous. Cinq viennent de l'électorat : ce sont les cinq sujets le plus souvent jugés déterminants pour le vote dans l'Enquête électorale française d'avril 2026 (Ipsos bva pour le Cevipof, la Fondation Jean-Jaurès et Le Monde), la préservation du système de santé, le pouvoir d'achat, un travail qui paie davantage, l'école et la sécurité des biens et des personnes. Le sixième, le climat, est un choix d'auteur, assumé : la carte a un seuil de génération, et le climat est l'objet qui dit le plus nettement ce qu'un programme fait de ce qu'il ne verra pas aboutir.

Les définitions retenues, le rattachement des 1 291 mesures et les lectures consolidées sont sur le [studio](https://studio.shaper.school/SEB/). Ce sont une illustration de ce que la carte permet, pas une mesure d'opinion. Elles appliquent les mêmes critères à tous, et elles servent si elles aident à voir où une initiative s'interrompt, et à la consolider par la mesure qui manque.


---

# Les seize cadrans

Chaque mesure est posée dans le cadran où elle agit, pas dans celui où elle se justifie. Pour chacun des seize, voici ce qu'on y range, qui le porte sur le terrain, les organismes qui en ont la charge, et à quoi l'on voit qu'il se grippe. Les signes de grippage ne visent personne : ce sont les symptômes qu'un citoyen peut constater par lui-même.

## Transmission

*Ce qu'on rend possible aux personnes et aux communautés, dans la durée.*

### Transmettre (Tr)

*planifier, citoyen.* L'école, ce qu'on lègue.

**Ce qu'on y range.** École et savoirs, retraites (pacte entre générations), héritage et donations, natalité.

**Qui le porte.** Les enseignants et les chefs d'établissement, les parents et leurs associations, les notaires, les partenaires sociaux pour les retraites.

**Les organismes.** Le ministère de l'Éducation nationale et les rectorats ; les communes pour les écoles, les départements pour les collèges, les régions pour les lycées ; l'assurance vieillesse et les régimes complémentaires ; le Conseil d'orientation des retraites.

**Quand il se grippe.** Des postes d'enseignants non pourvus à la rentrée, des élèves qui sortent sans diplôme, des actifs qui ne croient plus toucher de retraite.

### Cultiver (Cu)

*planifier, cité.* La culture commune, ce qui dure.

**Ce qu'on y range.** Culture commune, patrimoine, laïcité comme culture partagée, sport et arts de proximité.

**Qui le porte.** Les bibliothécaires, les animateurs, les clubs sportifs et leurs bénévoles, les artistes, les écoles de musique, les associations de patrimoine.

**Les organismes.** Le ministère de la Culture et ses directions régionales, le ministère des Sports et l'Agence nationale du sport, les communes et intercommunalités qui portent les équipements, la Fondation du patrimoine.

**Quand il se grippe.** Des équipements fermés ou qu'on n'entretient plus, des clubs qui manquent d'encadrants, un patrimoine qui se dégrade, des fêtes et des rendez-vous communs qui disparaissent.

### Émanciper (Em)

*projeter, citoyen.* Parcours, formation, autonomie.

**Ce qu'on y range.** Formation, orientation, emploi, autonomie des jeunes, enseignement supérieur.

**Qui le porte.** Les conseillers de France Travail et des missions locales, les formateurs, les maîtres d'apprentissage, les enseignants du supérieur, les employeurs.

**Les organismes.** France Travail, les missions locales, les régions pour la formation professionnelle, France compétences, les universités, les CROUS.

**Quand il se grippe.** Des jeunes ni en emploi ni en formation, une orientation subie, des formations sans débouché, des étudiants qui renoncent faute de logement.

### Fédérer (Fe)

*projeter, cité.* Projets collectifs, mobilisation.

**Ce qu'on y range.** Engagement, associations, coopératives, participation des salariés, mobilisation.

**Qui le porte.** Les bénévoles et les dirigeants associatifs, les syndicats, les coopérateurs, les volontaires du service civique, les réservistes.

**Les organismes.** L'Agence du service civique, les fédérations associatives et sportives, les instances de représentation des salariés dans les entreprises.

**Quand il se grippe.** Des bénévoles qui s'épuisent, des associations qui ferment faute de relève, un engagement qui ne dure que le temps d'une colère, des salariés tenus à l'écart des décisions qui les concernent.

## Ambition

*Le récit, la réforme, le cap du pays.*

### Régénérer (Re)

*planifier, territoire.* Climat, sols, eau, trente ans.

**Ce qu'on y range.** Climat, énergie à trente ans, eau, sols, biodiversité, agriculture de long terme.

**Qui le porte.** Les agriculteurs et les forestiers, les élus des syndicats d'eau et de rivière, les techniciens de l'environnement, les associations naturalistes, les entreprises de l'énergie.

**Les organismes.** Les agences de l'eau, l'Office français de la biodiversité, l'ADEME, les régions et leurs schémas d'aménagement, les chambres d'agriculture, le Haut Conseil pour le climat.

**Quand il se grippe.** Des nappes qui baissent et des restrictions d'eau chaque été, des sols qui s'artificialisent, des conflits d'usage de l'eau, des récoltes qui décrochent les années sèches.

### Fonder (Fo)

*planifier, nation.* Le récit, les institutions, le pays.

**Ce qu'on y range.** Constitution, régime, droits fondamentaux, nationalité, planification nationale de long terme, appartenance à l'Union, à Schengen, à l'euro, à l'OTAN.

**Qui le porte.** Les parlementaires quand ils révisent la Constitution, les juristes, les historiens, les corps intermédiaires, les citoyens quand on les consulte par référendum.

**Les organismes.** Le Parlement réuni en Congrès, le Conseil constitutionnel, le Conseil d'État, le Défenseur des droits, les organismes de prospective de l'État.

**Quand il se grippe.** Une abstention qui s'installe, des institutions jugées illégitimes, des réformes institutionnelles annoncées et jamais menées, un récit national que plus personne ne sait raconter.

### Développer (De)

*projeter, territoire.* Projet de territoire, mandat.

**Ce qu'on y range.** Logement et aménagement, décentralisation et découpage des collectivités, réindustrialisation locale, plans territoriaux.

**Qui le porte.** Les maires et les présidents d'intercommunalité, les urbanistes, les bailleurs sociaux, les promoteurs, les développeurs économiques, les chambres consulaires.

**Les organismes.** Les régions et les intercommunalités, les préfectures, l'Agence nationale de la cohésion des territoires, la Banque des territoires, les organismes HLM, les établissements publics d'aménagement.

**Quand il se grippe.** Des logements qu'on ne trouve pas ou qu'on ne peut pas payer, des zones d'activité sans emplois, des compétences enchevêtrées que personne ne pilote, des projets qui s'arrêtent au changement de majorité.

### Réformer (Rf)

*projeter, nation.* La loi, la réforme, le programme.

**Ce qu'on y range.** Lois nationales du mandat : fiscalité, travail, protection sociale, réforme de l'État.

**Qui le porte.** Les ministres et leurs cabinets, les parlementaires, les partenaires sociaux, les hauts fonctionnaires, les représentants d'intérêts.

**Les organismes.** Le Gouvernement, l'Assemblée nationale et le Sénat, le Conseil d'État pour l'avis sur les projets de loi, le Conseil économique, social et environnemental.

**Quand il se grippe.** Des lois votées qui attendent leurs décrets d'application, des réformes défaites à l'alternance suivante, une loi qui en empile une autre sans évaluer la précédente.

## Proximité

*Le vécu, le guichet, la réparation au plus près.*

### Assurer (As)

*gérer, citoyen.* Services du quotidien, guichet.

**Ce qu'on y range.** Services du quotidien, accès aux soins, prestations, guichet.

**Qui le porte.** Les agents d'accueil, les médecins traitants, les pharmaciens, les facteurs, les secrétaires de mairie, les conseillers France services.

**Les organismes.** Les caisses d'allocations familiales, l'Assurance maladie, France Travail, les mairies, le réseau France services, La Poste.

**Quand il se grippe.** Des droits qu'on ne réclame pas faute de savoir ou de pouvoir, des démarches en ligne qui excluent, des rendez-vous à plusieurs mois, des guichets qui ferment.

### Réguler (Rg)

*gérer, cité.* Vivre ensemble, espace public.

**Ce qu'on y range.** Règles du vivre ensemble, police de proximité, loyers, médias, espace public.

**Qui le porte.** Les policiers municipaux et nationaux de terrain, les médiateurs, les gardiens d'immeuble, les bailleurs, les journalistes, les commerçants.

**Les organismes.** Les mairies, au titre du pouvoir de police du maire ; les polices municipales ; les préfectures ; l'Arcom pour les médias ; les observatoires locaux des loyers.

**Quand il se grippe.** Des incivilités qui deviennent ordinaires, des espaces publics qu'on évite, des loyers qui chassent les habitants, une information à laquelle on ne croit plus.

### Secourir (Se)

*réparer, citoyen.* Urgence sociale, vie chère.

**Ce qu'on y range.** Urgence sociale, vie chère, revalorisations et salaires présentés comme réparation, aide sociale à l'enfance.

**Qui le porte.** Les travailleurs sociaux, les bénévoles des associations d'aide, les éducateurs de l'aide sociale à l'enfance, les équipes du 115.

**Les organismes.** Les centres communaux d'action sociale, les départements pour l'aide sociale à l'enfance et le RSA, le Samu social, les associations d'aide alimentaire.

**Quand il se grippe.** Des files d'attente aux distributions alimentaires, un 115 saturé, des enfants placés sans solution, des aides d'urgence qui deviennent permanentes sans le dire.

### Réconcilier (Rc)

*réparer, cité.* Le lien abîmé, la confiance.

**Ce qu'on y range.** Confiance abîmée, discriminations, police et population, amnisties.

**Qui le porte.** Les médiateurs, les éducateurs de prévention, les associations de quartier, les responsables des cultes, les délégués du Défenseur des droits.

**Les organismes.** Le Défenseur des droits, les inspections de la police et de la gendarmerie, la délégation interministérielle à la lutte contre le racisme, l'antisémitisme et la haine anti-LGBT, les conseils citoyens.

**Quand il se grippe.** Des émeutes après un drame, des contrôles vécus comme une humiliation, des communautés qui ne se parlent plus, des plaintes pour discrimination sans suite.

## Régalien et administration

*La machine publique, qui tient et qui protège.*

### Administrer (Ad)

*gérer, territoire.* Budgets, compétences, équipements.

**Ce qu'on y range.** Budgets et compétences locales existantes, hôpitaux, équipements, opérateurs publics.

**Qui le porte.** Les directeurs généraux des services, les directeurs d'hôpital, les agents territoriaux, les techniciens, les élus chargés des finances.

**Les organismes.** Les collectivités, les agences régionales de santé, les hôpitaux, les chambres régionales des comptes, les opérateurs de transport, d'eau et d'énergie.

**Quand il se grippe.** Des équipements qui vieillissent faute d'entretien, des services fermés l'été faute de personnel, des budgets votés en retard, des compétences dont plus personne ne sait qui les exerce.

### Garantir (Ga)

*gérer, nation.* Régalien, continuité de l'État.

**Ce qu'on y range.** Régalien : budget et dette de l'État, justice, sécurité, frontières, défense nationale, violences faites aux femmes et aux enfants.

**Qui le porte.** Les magistrats et les greffiers, les policiers et les gendarmes, les militaires, les douaniers, les agents des finances publiques.

**Les organismes.** Les ministères de l'Intérieur, de la Justice, des Armées, de l'Économie et des Finances ; les juridictions ; la Cour des comptes ; l'Office français de l'immigration et de l'intégration.

**Quand il se grippe.** Des délais de justice qui s'allongent, des peines prononcées et non exécutées, une charge de la dette qui grossit, des plaintes qui n'aboutissent pas.

### Réhabiliter (Rh)

*réparer, territoire.* Friches, déserts, dette locale.

**Ce qu'on y range.** Déserts médicaux, friches, rénovation, territoires en retard (dont Outre-mer).

**Qui le porte.** Les élus des petites villes et des communes rurales, les bailleurs, les opérateurs de rénovation, les établissements fonciers, les soignants qui s'installent.

**Les organismes.** L'Agence nationale pour la rénovation urbaine, l'Agence nationale de l'habitat, l'Agence nationale de la cohésion des territoires et ses programmes pour les centres-villes et les petites villes, les établissements publics fonciers, le ministère des Outre-mer.

**Quand il se grippe.** Des centres-bourgs aux vitrines vides, des friches qu'on ne dépollue pas, des cantons sans médecin, des écarts de niveau de vie qui persistent avec les Outre-mer.

### Reconnaître (Rn)

*réparer, nation.* La faute, la mémoire, la dette.

**Ce qu'on y range.** Mémoire, faute de l'État, indemnisation des victimes, dette au sens moral.

**Qui le porte.** Les historiens, les associations de victimes et de mémoire, les avocats, les enseignants.

**Les organismes.** L'Office national des combattants et des victimes de guerre, les fonds d'indemnisation des victimes (d'infractions, d'accidents médicaux), les Archives nationales.

**Quand il se grippe.** Des mémoires qui s'opposent, des victimes qui attendent des décennies une reconnaissance, une faute niée puis reconnue trop tard.


---

# Les conventions de pose

**La règle de base.** Chaque mesure est posée dans le cadran où elle agit, pas dans celui où elle se justifie. Une mesure annoncée au nom des générations futures mais qui répare une injustice présente se pose dans « réparer ». L'écart entre les deux se note quand il dessine un trajet.

**Une mesure, c'est un acte.** Une formule sans mesure attachée n'est pas relevée.

## Ce qu'on range dans chaque cadran

| Cadran | Ce qu'on y range |
| --- | --- |
| Transmettre | école et savoirs, retraites (pacte entre générations), héritage et donations, natalité |
| Cultiver | culture commune, patrimoine, laïcité comme culture partagée, sport et arts de proximité |
| Régénérer | climat, énergie à trente ans, eau, sols, biodiversité, agriculture de long terme |
| Fonder | Constitution, régime, droits fondamentaux, nationalité, planification nationale de long terme, appartenance à l'Union, à Schengen, à l'euro, à l'OTAN |
| Émanciper | formation, orientation, emploi, autonomie des jeunes, enseignement supérieur |
| Fédérer | engagement, associations, coopératives, participation des salariés, mobilisation |
| Développer | logement et aménagement, décentralisation et découpage des collectivités, réindustrialisation locale, plans territoriaux |
| Réformer | lois nationales du mandat : fiscalité, travail, protection sociale, réforme de l'État |
| Assurer | services du quotidien, accès aux soins, prestations, guichet |
| Réguler | règles du vivre ensemble, police de proximité, loyers, médias, espace public |
| Administrer | budgets et compétences locales existantes, hôpitaux, équipements, opérateurs publics |
| Garantir | régalien : budget et dette de l'État, justice, sécurité, frontières, défense nationale, violences faites aux femmes et aux enfants |
| Secourir | urgence sociale, vie chère, revalorisations et salaires présentés comme réparation, aide sociale à l'enfance |
| Réconcilier | confiance abîmée, discriminations, police et population, amnisties |
| Réhabiliter | déserts médicaux, friches, rénovation, territoires en retard (dont Outre-mer) |
| Reconnaître | mémoire, faute de l'État, indemnisation des victimes, dette au sens moral |

## Quand deux cadrans sont possibles

Dix précisions règlent les cas déjà rencontrés.

1. L'immigration, légale ou irrégulière, l'asile et les expulsions vont à Garantir. La nationalité et le droit du sol vont à Fonder.
2. Une règle d'or budgétaire va à Fonder si elle passe par la Constitution ou par référendum, à Garantir sinon.
3. Le service national, le service civique et la réserve vont à Fédérer.
4. La concentration et l'indépendance des médias vont à Réguler.
5. Parcoursup et l'orientation vont à Émanciper. Les mesures de rattrapage des Outre-mer vont à Réhabiliter, les plans d'investissement et les compétences locales à Développer ou à Administrer.
6. Une formule sans mesure attachée n'est pas relevée.
7. Ce qu'un candidat présente en campagne comme une réparation (salaires, minima, prix de l'énergie, aide sociale à l'enfance) va à Secourir, même si la mesure passerait par la loi une fois élu.
8. Les violences faites aux femmes et aux enfants vont à Garantir : une protection durable, par la loi et la justice.
9. Sortir de l'Union, de Schengen, de l'euro ou de l'OTAN, comme fédérer l'Europe, va à Fonder : l'acte change l'appartenance du pays et engage plusieurs générations. Le reste de l'Europe et de l'international demeure hors carte.
10. Développer reçoit ce qui redistribue le pouvoir et l'aménagement (découpage, transferts de compétences) ; Administrer, ce qui fait tourner l'existant.

## Hors carte

La carte s'arrête à la nation, à une exception près : sortir de l'Union, de Schengen, de l'euro ou de l'OTAN, ou fédérer l'Europe, change l'appartenance du pays et se pose dans Fonder. Le reste de l'Europe, l'international, la défense extérieure et la machinerie de campagne sont relevés à part, en une ligne par candidat. Ce n'est pas les mettre de côté : la nation se lit dans l'écosystème mondial, et ses choix ne s'extraient ni de l'Europe ni de la défense. Les lignes « Hors carte » disent ce qui conditionne la grille, pas ce qui compterait moins.

## Les frontières fragiles

Ce sont les frontières sur lesquelles des lecteurs différents se séparent le plus souvent. Une mesure qui y tombe mérite un second choix et une confiance notée dans le fichier de pose.

- Fédérer ou Fonder
- Administrer ou Développer
- Développer ou Réformer
- Développer ou Régénérer
- Assurer ou Transmettre
- Émanciper ou Transmettre
- Secourir ou Réformer

Les clarifications à venir seront datées dans `../JOURNAL.md`. Une proposition sur une frontière se fait par une question publique : voir `../CONTRIBUER.md`.


---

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

Un point fragile, à garder en tête : le niveau « dominant » est celui sur lequel des lecteurs différents s'accordent le moins. Sa règle chiffrée est récente et pourra bouger ; chaque changement sera daté dans `../JOURNAL.md`.


---

# Le format des fichiers

Le fichier de pose est un tableau CSV, une mesure par ligne. Un tableur l'écrit très bien : enregistrez au format CSV (UTF-8). La virgule et le point-virgule sont acceptés comme séparateurs.

| colonne | obligatoire | contenu |
| --- | --- | --- |
| `id` | non | un identifiant court : le préfixe de l'ensemble et un numéro (`CAN-01`) |
| `mesure` | non, mais utile | la mesure, en une ligne |
| `cadran` | oui | le code (`Tr`), le verbe (`Transmettre`, avec ou sans accent) ou `HC` pour hors carte |
| `second_choix` | non | un autre cadran possible, quand on hésite |
| `confiance` | non | de 0 (doute fort) à 3 (sûr) |
| `structurante` | non | `oui` si la mesure structure l'ensemble (voir les niveaux) |
| `source` | non | d'où vient la mesure : document, page, adresse |
| `objets` | non | ce que la mesure porte, en quelques mots ; plusieurs objets séparés par un point-virgule (`santé ; mobilités`). Voir les objets et les initiatives traversantes |

Un modèle vide : `modele-pose.csv`.

Le moteur écrit trois fichiers : `niveaux.csv` (le niveau de chaque cadran et son nombre de mesures), `grille.svg` (la grille, aux codes visuels communs) et `lecture.md` (les zones, les vides, les seuils, le motif minimum et les mesures à relire). Quand la colonne `objets` est remplie, il écrit aussi `trajectoires.svg`, et la lecture gagne une section sur les objets et les initiatives traversantes.

Si la pose est écrite avec le point-virgule comme séparateur de colonnes, mettez la case `objets` entre guillemets, ou séparez les objets par une barre verticale (`santé | mobilités`).

Les codes des seize cadrans :

| | citoyen | cité | territoire | nation |
| --- | --- | --- | --- | --- |
| planifier | Tr Transmettre | Cu Cultiver | Re Régénérer | Fo Fonder |
| projeter | Em Émanciper | Fe Fédérer | De Développer | Rf Réformer |
| gérer | As Assurer | Rg Réguler | Ad Administrer | Ga Garantir |
| réparer | Se Secourir | Rc Réconcilier | Rh Réhabiliter | Rn Reconnaître |


---

# Les codes visuels communs

Pour que toutes les grilles se ressemblent, et qu'un lecteur passe de l'une à l'autre sans réapprendre.

- **Orientation.** Planifier en haut, réparer en bas ; citoyen à gauche, nation à droite. Les temps à gauche, les rayons en bas. Le verbe en gras en haut de chaque cadran.
- **Niveaux 0 à 3.** Une seule teinte neutre, la couleur du texte, à opacité croissante : sans fond, 7 %, 20 %, 42 %. Pas de couleur pour un niveau.
- **Seuils.** Deux lignes en tirets discrets : entre projeter et planifier (génération), entre cité et territoire (institution).
- **Accent.** Un seul, bleu, réservé à ce dont parle le titre. Un contour bleu en pointillé signale un cadran absent ou non interrogé.
- **Écarts à une référence** (indice, 100 = ensemble). Bleu au-dessus, gris en dessous, rien entre les deux.
- **Robustesse.** Vert atténué pour ce qui tient, rouge atténué pour ce qui flotte.
- **Comparaison.** Des petites grilles côte à côte, au même gabarit, plutôt qu'une grande grille chargée.
- **Textes.** Le titre énonce le constat avec son chiffre. Une légende de deux lignes au plus. La source en pied.
- **Thèmes.** Des couleurs qui tiennent en clair et en sombre.

Valeurs de référence : fond blanc `#ffffff`, pour que les schémas s'impriment sans teinte, encre `#1b1530`, encre douce `#55546b`, accent `#1f4fd1`, vert `#3f7d5a`, rouge `#a8554c`.


**Les trajectoires des objets.** Une couleur par objet, toujours dans le même ordre : bleu `#257de0`, orange `#f47230`, vert d'eau `#00b894`, jaune `#f2a600`, rose `#ee7fac`, vert `#008a17`, violet `#6a4ce2`, rouge `#ec4647`. Au-delà de huit objets, les suivants restent gris. Dans la grande matrice, tous les tracés sont gris clair (`#c4c4c4`) : la couleur est réservée aux petites matrices, une par objet.

