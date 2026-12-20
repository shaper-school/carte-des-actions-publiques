#!/usr/bin/env python3
# Required Notice: Copyright (c) 2026 Anuhi Lou, Shaper School (https://studio.shaper.school/SEB)
# Licence : PolyForm Noncommercial 1.0.0 (voir LICENCE-code.md).
"""Remet le dépôt d'aplomb après une modification de la carte.

    python3 outils/assembler.py

1. Écrit carte/cadrans.md (les seize fiches) depuis carte/carte.json.
2. Recopie dans skill/carte-des-actions-publiques/ la carte, le moteur et les textes de référence,
   pour que le dossier du skill se suffise à lui-même.
3. Écrit skill/instructions-generiques.md, la même chose en un seul fichier.
4. Redessine les schémas de lecture (outils/figures.py), la grille vierge et l'exemple.

La source est toujours carte/, protocole/ et moteur/ : ne jamais modifier les copies du dossier skill/.
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SKILL = RACINE / "skill" / "carte-des-actions-publiques"
REFERENCES = ["carte/axes-et-seuils.md", "carte/zones.md", "carte/liminaires.md", "carte/charniere.md", "carte/initiatives.md", "carte/cadrans.md",
              "carte/conventions.md", "carte/niveaux.md", "protocole/format.md", "codes-visuels.md"]


TITRES = {"axes-et-seuils": "Deux axes, deux seuils, une règle", "zones": "Les quatre zones",
          "liminaires": "Les espaces liminaires", "initiatives": "Les objets et les initiatives traversantes", "charniere": "La ligne gérer est une charnière", "cadrans": "Les seize cadrans",
          "conventions": "Les conventions de pose", "niveaux": "Les niveaux", "format": "Le format des fichiers",
          "codes-visuels": "Les codes visuels communs"}


def fiches():
    c = json.loads((RACINE / "carte" / "carte.json").read_text(encoding="utf-8"))
    o = ["# Les seize cadrans", "",
         "Chaque mesure est posée dans le cadran où elle agit, pas dans celui où elle se justifie. Pour chacun des seize, "
         "voici ce qu'on y range, qui le porte sur le terrain, les organismes qui en ont la charge, et à quoi l'on voit qu'il se grippe. "
         "Les signes de grippage ne visent personne : ce sont les symptômes qu'un citoyen peut constater par lui-même.", ""]
    for z in c["zones"]:
        o += [f"## {z['nom']}", "", f"*{z['ligne'][0].upper() + z['ligne'][1:]}*", ""]
        for code in z["cadrans"]:
            x = next(k for k in c["cadrans"] if k["code"] == code)
            o += [f"### {x['verbe']} ({x['code']})", "",
                  f"*{x['temps']}, {x['rayon']}.* {x['definition'][0].upper() + x['definition'][1:]}.", "",
                  f"**Ce qu'on y range.** {x['on_y_range'][0].upper() + x['on_y_range'][1:]}.", "",
                  f"**Qui le porte.** {x['qui_le_porte'][0].upper() + x['qui_le_porte'][1:]}", "",
                  f"**Les organismes.** {x['organismes'][0].upper() + x['organismes'][1:]}", "",
                  f"**Quand il se grippe.** {x['quand_il_se_grippe'][0].upper() + x['quand_il_se_grippe'][1:]}", ""]
    (RACINE / "carte" / "cadrans.md").write_text("\n".join(o), encoding="utf-8")


def skill():
    (SKILL / "references").mkdir(parents=True, exist_ok=True)
    (SKILL / "scripts").mkdir(exist_ok=True)
    for r in REFERENCES:
        texte = (RACINE / r).read_text(encoding="utf-8")
        texte = re.sub(r"\[([^\]]*)\]\((?:\.\./)+[^)]*\)", r"\1", texte)   # les liens internes du dépôt n'ont plus de sens ici
        texte = re.sub(r"\[([^\]]*)\]\((modele-pose\.csv)\)", r"\1", texte)
        (SKILL / "references" / Path(r).name).write_text(texte, encoding="utf-8")
    shutil.copytree(RACINE / "carte" / "figures", SKILL / "references" / "figures", dirs_exist_ok=True)
    shutil.copy(RACINE / "carte" / "carte.json", SKILL / "carte.json")
    shutil.copy(RACINE / "moteur" / "grille.py", SKILL / "scripts" / "grille.py")
    shutil.copy(RACINE / "LICENCE.md", SKILL / "LICENCE.md")
    shutil.copy(RACINE / "LICENCE-code.md", SKILL / "LICENCE-code.md")
    corps = (SKILL / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[2].strip()
    o = ["# La carte des Actions Publiques : instructions en un seul fichier", "",
         "Ce fichier reprend le skill `carte-des-actions-publiques` et ses textes de référence en un seul document, "
         "pour les outils qui ne lisent pas les skills. Le moteur de grille n'y est pas : les niveaux se calculent à la main, "
         "avec la règle du fichier « Les niveaux » ci-dessous.", "", "Licence : CC BY-NC 4.0, Anuhi Lou, studio.shaper.school/SEB.", "",
         "---", "", re.sub(r"`references/([a-z-]+)\.md`", lambda m: "la section « " + TITRES[m.group(1)] + " »", corps).replace("`scripts/grille.py`", "le moteur (non inclus ici)")]
    for r in REFERENCES:
        o += ["", "---", "", (SKILL / "references" / Path(r).name).read_text(encoding="utf-8").replace("\n# ", "\n## ")]
    (RACINE / "skill" / "instructions-generiques.md").write_text("\n".join(o) + "\n", encoding="utf-8")


def dessins():
    subprocess.run([sys.executable, str(RACINE / "outils" / "figures.py")], check=True)
    moteur = str(RACINE / "moteur" / "grille.py")
    subprocess.run([sys.executable, moteur, "--vierge", "--sortie", str(RACINE / "grille-vierge")], check=True)
    ex = RACINE / "exemples" / "canton-sans-medecin"
    subprocess.run([sys.executable, moteur, str(ex / "pose.csv"), "--titre", "Exemple : un canton sans médecin", "--sortie", str(ex)], check=True)
    shutil.copy(ex / "trajectoires.svg", RACINE / "carte" / "figures" / "trajectoires-exemple.svg")


if __name__ == "__main__":
    fiches()
    dessins()
    skill()
    print("Dépôt assemblé. Pensez à refaire le PDF de la grille vierge si la carte a changé (voir grille-vierge/LISEZMOI.md).")
