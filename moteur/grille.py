#!/usr/bin/env python3
# Required Notice: Copyright (c) 2026 Anuhi Lou, Shaper School (https://studio.shaper.school/SEB)
# Licence : PolyForm Noncommercial 1.0.0 (voir LICENCE-code.md).
"""Le moteur de la carte des Actions Publiques.

À partir d'une pose (un fichier CSV : une mesure par ligne, avec son cadran), il calcule
le niveau de chaque cadran, dessine la grille et écrit une première lecture.

    python3 grille.py pose.csv --titre "Mon programme" --sortie resultats/
    python3 grille.py --vierge --sortie grille-vierge/

Aucune dépendance : Python 3.8 ou plus suffit.
"""
import argparse
import csv
import json
import sys
import unicodedata
from pathlib import Path
from xml.sax.saxutils import escape

ICI = Path(__file__).resolve().parent
ENCRE, FOND, DOUX, ACCENT = "#1b1530", "#f2eee7", "#55546b", "#1f4fd1"
OPACITES = [0, .07, .20, .42]   # vide, présent, nourri, dominant
OUI = {"oui", "o", "1", "x", "vrai", "yes", "y"}


# ---------------------------------------------------------------- la carte

def charger_carte(chemin=None):
    """La carte (cadrans, temps, rayons, seuils, niveaux, zones). Cherchée à côté du script, puis dans ../carte/."""
    essais = [Path(chemin)] if chemin else [ICI / "carte.json", ICI.parent / "carte" / "carte.json", ICI.parent / "carte.json"]
    for p in essais:
        if p.is_file():
            return json.loads(p.read_text(encoding="utf-8"))
    sys.exit("carte.json introuvable : indiquez-le avec --carte.")


def sans_accent(s):
    return "".join(ch for ch in unicodedata.normalize("NFD", s.strip().lower()) if unicodedata.category(ch) != "Mn")


def reconnaitre(valeur, carte):
    """Un cadran donné par son code (Tr), son verbe (Transmettre, avec ou sans accent) ou HC pour hors carte."""
    v = sans_accent(valeur)
    if v in {"hc", "hors carte", "hors-carte"}:
        return "HC"
    for c in carte["cadrans"]:
        if v in {c["code"].lower(), sans_accent(c["verbe"])}:
            return c["code"]
    return None


# ---------------------------------------------------------------- la pose

def lire_pose(chemin, carte):
    """Lit le CSV de pose. Colonnes reconnues : id, mesure, cadran, second_choix, confiance, structurante, source.
    Seule la colonne cadran est obligatoire ; le séparateur (virgule ou point-virgule) est détecté."""
    texte = Path(chemin).read_text(encoding="utf-8-sig")
    dialecte = csv.Sniffer().sniff(texte.splitlines()[0], delimiters=",;\t")
    lignes = list(csv.DictReader(texte.splitlines(), dialect=dialecte))
    if not lignes or "cadran" not in {k.strip().lower() for k in lignes[0]}:
        sys.exit("La pose doit avoir au moins une colonne « cadran ».")
    mesures, erreurs = [], []
    for n, brut in enumerate(lignes, start=2):
        l = {k.strip().lower(): (v or "").strip() for k, v in brut.items() if k}
        if not any(l.values()):
            continue
        code = reconnaitre(l.get("cadran", ""), carte)
        if not code:
            erreurs.append(f"ligne {n} : cadran inconnu « {l.get('cadran', '')} »")
            continue
        second = reconnaitre(l["second_choix"], carte) if l.get("second_choix") else None
        try:
            confiance = int(l["confiance"]) if l.get("confiance") else None
        except ValueError:
            erreurs.append(f"ligne {n} : confiance « {l['confiance']} » (attendu : 0, 1, 2 ou 3)")
            continue
        mesures.append({"id": l.get("id") or f"M-{len(mesures) + 1:02d}", "mesure": l.get("mesure", ""), "cadran": code,
                        "second_choix": second, "confiance": confiance,
                        "structurante": l.get("structurante", "").lower() in OUI, "source": l.get("source", "")})
    if erreurs:
        sys.exit("La pose contient des erreurs :\n  " + "\n  ".join(erreurs))
    return mesures


def niveaux(mesures, carte):
    """La règle des niveaux, rapportée à la taille de l'ensemble (les mesures hors carte ne comptent pas).
    dominant : au moins 8 % des mesures et au moins quatre ; nourri : trois ou plus, ou une mesure structurante ;
    présent : une ou deux ; vide : aucune."""
    posees = [m for m in mesures if m["cadran"] != "HC"]
    total = len(posees)
    res = {}
    for c in carte["cadrans"]:
        ici = [m for m in posees if m["cadran"] == c["code"]]
        n = len(ici)
        if n >= 4 and n / total >= .08:
            niv = 3
        elif n >= 3 or (n and any(m["structurante"] for m in ici)):
            niv = 2
        elif n:
            niv = 1
        else:
            niv = 0
        res[c["code"]] = {"nombre": n, "niveau": niv}
    return res, total


# ---------------------------------------------------------------- la lecture

def lecture(mesures, niv, total, carte, titre):
    noms = [x["nom"] for x in carte["niveaux"]]
    verbe = {c["code"]: c["verbe"] for c in carte["cadrans"]}
    cad = carte["cadrans"]
    hc = [m for m in mesures if m["cadran"] == "HC"]
    pct = lambda n: f"{round(100 * n / total)} %" if total else "0 %"
    o = [f"# {titre}", "", f"{total} mesure{'s' if total > 1 else ''} posée{'s' if total > 1 else ''} sur la carte"
         + (f", {len(hc)} hors carte." if hc else "."), ""]

    # zones
    par_zone = [(z["nom"], sum(niv[c]["nombre"] for c in z["cadrans"])) for z in carte["zones"]]
    haut = max(n for _, n in par_zone) if par_zone else 0
    centre = [z for z, n in par_zone if n == haut and n]
    o += ["## Le profil des quatre zones", "",
          ("Centre de gravité : " + " et ".join(centre) + f" ({pct(haut)})." if centre else "Aucune mesure posée."), "",
          "| zone | part | ce qu'elle porte | on y est jugé sur | son piège |", "| --- | --- | --- | --- | --- |"]
    for z in carte["zones"]:
        n = sum(niv[c]["nombre"] for c in z["cadrans"])
        o.append(f"| {z['nom']} | {pct(n)} | {z.get('ligne', '')} | {z.get('juge_sur', '')} : {z.get('question', '')} | {z.get('piege', '')} |")
    absentes = [z for z, n in par_zone if not n]
    o += ["", ("Zones absentes : " + ", ".join(absentes) + "." if absentes else "Les quatre zones sont présentes."), "",
          "Une répartition n'est ni bonne ni mauvaise en soi. Deux questions pour la lire : correspond-elle à la place "
          "de celui qui porte ces mesures (un acteur local n'a pas la carte d'un candidat à la plus haute marche) ? "
          "Et au moment (en campagne, l'Ambition prime ; dans les débats, le Régalien et l'administration ; sur le terrain, la Proximité) ?", ""]

    # niveaux
    o += ["## Les niveaux", "", "| temps | " + " | ".join(r["nom"] for r in carte["rayons"]) + " |",
          "| --- |" + " --- |" * len(carte["rayons"])]
    for t in carte["temps"]:
        ligne = [c for c in cad if c["temps"] == t["nom"]]
        o.append(f"| {t['nom']} | " + " | ".join(f"{c['verbe']} : {noms[niv[c['code']]['niveau']]} ({niv[c['code']]['nombre']})" for c in ligne) + " |")
    o.append("")

    # vides et seuils
    vides = [c["verbe"] for c in cad if not niv[c["code"]]["nombre"]]
    col = {r["nom"]: sum(niv[c["code"]]["nombre"] for c in cad if c["rayon"] == r["nom"]) for r in carte["rayons"]}
    lig = {t["nom"]: sum(niv[c["code"]]["nombre"] for c in cad if c["temps"] == t["nom"]) for t in carte["temps"]}
    rayons = [r["nom"] for r in carte["rayons"]]
    pleines = [i for i, r in enumerate(rayons) if col[r]]
    sautees = [rayons[i] for i in range(min(pleines), max(pleines) + 1) if not col[rayons[i]]] if pleines else []
    generation = lig[carte["temps"][0]["nom"]] > 0
    gauche, droite = col[rayons[0]] + col[rayons[1]], col[rayons[2]] + col[rayons[3]]
    o += ["## Les vides et les seuils", "",
          "Cadrans vides : " + (", ".join(vides) if vides else "aucun") + ".",
          "Colonnes absentes : " + (", ".join(r for r in rayons if not col[r]) or "aucune") + ".",
          "Lignes absentes : " + (", ".join(t for t in lig if not lig[t]) or "aucune") + ".", "",
          "Seuil de génération : " + ("franchi, des mesures engagent les générations suivantes." if generation
                                       else "non franchi ; rien n'engage au-delà du mandat."),
          "Seuil de l'institution : " + ("des deux côtés, des gens qu'on rencontre aux institutions qu'on gouverne." if gauche and droite
                                          else "d'un seul côté."), ""]

    # les joints : orphelines et cases hautes sans base
    grille4 = [[c["code"] for c in cad if c["temps"] == t["nom"]] for t in carte["temps"]]   # ligne 0 = planifier
    plein = lambda k, j: 0 <= k < 4 and 0 <= j < 4 and niv[grille4[k][j]]["nombre"] > 0
    orphelines = [verbe[grille4[k][j]] for k in range(4) for j in range(4)
                  if plein(k, j) and not any(plein(k + a, j + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))]
    sans_base = [f"{verbe[grille4[k][j]]} (sans {verbe[grille4[k + 1][j]]})" for k in range(2) for j in range(4)
                 if plein(k, j) and not plein(k + 1, j)]
    o += ["## Les joints", "",
          "Cases orphelines, peuplées sans aucune voisine peuplée : " + (", ".join(orphelines) if orphelines else "aucune") + ".",
          "Cases hautes sans base, une case de projet ou de planification sans rien juste en dessous : "
          + (", ".join(sans_base) if sans_base else "aucune") + ".", "",
          "Une case ne tient que sur celle du dessous : on ne projette pas ce qu'on ne gère pas. Une voisine peuplée ne prouve pas "
          "un lien ; elle le rend seulement possible. Les relais et les passages se vérifient à la main (voir les espaces liminaires).", ""]

    # motif minimum
    c1, c2, c3 = all(col[r] for r in rayons), generation, not sautees
    o += ["## Le motif minimum", "",
          f"- Au moins une mesure par colonne : {'oui' if c1 else 'non'}.",
          f"- Au moins une mesure au-dessus du seuil de génération : {'oui' if c2 else 'non'}.",
          f"- Aucune colonne sautée : {'oui' if c3 else 'non, ' + ', '.join(sautees)}.", "",
          "Le moteur ne connaît pas les trajets d'une mesure à l'autre : il signale les colonnes sautées, "
          "pas les diagonales. Les trajets se lisent à la main.", ""]

    # à relire
    fragiles = [m for m in mesures if (m["confiance"] is not None and m["confiance"] <= 1) or m["second_choix"]]
    if fragiles:
        o += ["## À relire", "", "Mesures posées avec une confiance faible ou un second choix : les frontières à discuter.", ""]
        for m in fragiles:
            sc = f", second choix {verbe.get(m['second_choix'], m['second_choix'])}" if m["second_choix"] else ""
            cf = f", confiance {m['confiance']}" if m["confiance"] is not None else ""
            o.append(f"- {m['id']} {m['mesure']} : {verbe.get(m['cadran'], 'hors carte')}{sc}{cf}.")
        o.append("")
    if hc:
        o += ["## Hors carte", ""] + [f"- {m['id']} {m['mesure']}" for m in hc] + [""]
    o += ["---", "", "La grille montre une forme, pas une valeur. Elle dit où une mesure porte, dans la société et dans le temps ; "
          "elle ne dit pas si elle est bonne.", ""]
    return "\n".join(o)


# ---------------------------------------------------------------- le dessin

def svg_grille(carte, niv=None, titre="", vierge=False):
    """La grille aux codes visuels communs : planifier en haut, réparer en bas, citoyen à gauche, nation à droite ;
    une seule teinte à opacité croissante ; les deux seuils en tirets."""
    L, H, E, S = (250, 150, 6, 18) if vierge else (120, 82, 4, 14)
    G, B, T = (34, 34, 56) if vierge else (28, 28, 34 if titre else 6)
    noms = [x["nom"] for x in carte["niveaux"]]
    pos = lambda i: (G + (i % 4) * (L + E) + (S if i % 4 > 1 else 0), T + (i // 4) * (H + E) + (S if i // 4 > 0 else 0))
    larg, haut = G + 4 * L + 3 * E + S + 6, T + 4 * H + 3 * E + S + B + (30 if vierge else 0)
    f = 'font-family="Helvetica Neue, Helvetica, Arial, sans-serif"'
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {larg} {haut}" width="{larg}" height="{haut}" {f}>',
         f'<title>{escape(titre or carte["titre"])}</title>', f'<rect width="{larg}" height="{haut}" fill="{FOND}"/>']
    if titre:
        o.append(f'<text x="{G}" y="{T - 12 if vierge else 20}" font-size="{20 if vierge else 14}" font-weight="700" fill="{ENCRE}">{escape(titre)}</text>')
    for k, t in enumerate(carte["temps"]):
        y = pos(4 * k)[1] + H / 2
        o.append(f'<text transform="translate({G - 12} {y}) rotate(-90)" text-anchor="middle" font-size="{13 if vierge else 10}" fill="{DOUX}">{t["nom"]}</text>')
    for k, r in enumerate(carte["rayons"]):
        o.append(f'<text x="{pos(k)[0] + L / 2}" y="{T + 4 * H + 3 * E + S + 20}" text-anchor="middle" font-size="{13 if vierge else 10}" fill="{DOUX}">{r["nom"]}</text>')
    for i, c in enumerate(carte["cadrans"]):
        x, y = pos(i)
        n = 0 if vierge else niv[c["code"]]["niveau"]
        nb = 0 if vierge else niv[c["code"]]["nombre"]
        o.append(f'<rect x="{x}" y="{y}" width="{L}" height="{H}" rx="3" fill="{ENCRE}" fill-opacity="{OPACITES[n]}" stroke="{ENCRE}" stroke-opacity=".55"/>')
        o.append(f'<text x="{x + 9}" y="{y + (24 if vierge else 20)}" font-size="{16 if vierge else 12}" font-weight="700" fill="{ENCRE}">{c["verbe"]}</text>')
        if vierge:
            o.append(f'<text x="{x + 9}" y="{y + 42}" font-size="11" fill="{DOUX}">{escape(c["definition"])}</text>')
            for j in range(4):
                yy = y + 68 + j * 21
                o.append(f'<line x1="{x + 9}" y1="{yy}" x2="{x + L - 9}" y2="{yy}" stroke="{ENCRE}" stroke-opacity=".15"/>')
        else:
            o.append(f'<text x="{x + 9}" y="{y + 38}" font-size="10" fill="{DOUX}">{noms[n]}{f", {nb} mesure" + ("s" if nb > 1 else "") if nb else ""}</text>')
    xs = pos(2)[0] - (E + S) / 2
    ys = pos(4)[1] - (E + S) / 2
    bas = T + 4 * H + 3 * E + S
    o.append(f'<path d="M{xs} {T - 4}V{bas + 4}M{G - 4} {ys}H{G + 4 * L + 3 * E + S + 4}" stroke="{ENCRE}" stroke-opacity=".6" stroke-width="1.4" stroke-dasharray="5 4" fill="none"/>')
    if vierge:
        o.append(f'<text x="{xs + 6}" y="{T - 8}" font-size="10" fill="{DOUX}">seuil de l\'institution</text>')
        o.append(f'<text x="{G + 4 * L + 3 * E + S}" y="{ys - 5}" text-anchor="end" font-size="10" fill="{DOUX}">seuil de génération</text>')
        o.append(f'<text x="{G}" y="{haut - 14}" font-size="10" fill="{DOUX}">La carte des Actions Publiques, Anuhi Lou, studio.shaper.school/SEB. CC BY-NC 4.0. '
                 f'Une mesure se pose dans le cadran où elle agit, pas dans celui où elle se justifie.</text>')
    o.append("</svg>")
    return "\n".join(o)


# ---------------------------------------------------------------- l'entrée

def main():
    a = argparse.ArgumentParser(description="Calcule les niveaux, dessine la grille et écrit une première lecture.")
    a.add_argument("pose", nargs="?", help="le fichier CSV de pose")
    a.add_argument("--titre", default="", help="le titre de la grille")
    a.add_argument("--sortie", default=".", help="le dossier où écrire les résultats")
    a.add_argument("--carte", help="un autre fichier carte.json")
    a.add_argument("--vierge", action="store_true", help="dessiner la grille vierge, à imprimer")
    arg = a.parse_args()
    carte = charger_carte(arg.carte)
    sortie = Path(arg.sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    if arg.vierge:
        (sortie / "grille-vierge.svg").write_text(svg_grille(carte, titre=arg.titre or carte["titre"], vierge=True), encoding="utf-8")
        print(f"Écrit : {sortie / 'grille-vierge.svg'}")
        return
    if not arg.pose:
        a.error("indiquez un fichier de pose, ou --vierge")
    mesures = lire_pose(arg.pose, carte)
    niv, total = niveaux(mesures, carte)
    if not total:
        sys.exit("Aucune mesure posée sur la carte.")
    titre = arg.titre or Path(arg.pose).stem
    with open(sortie / "niveaux.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["cadran", "verbe", "temps", "rayon", "zone", "mesures", "niveau", "nom_du_niveau"])
        for c in carte["cadrans"]:
            n = niv[c["code"]]
            w.writerow([c["code"], c["verbe"], c["temps"], c["rayon"], c.get("zone", ""), n["nombre"], n["niveau"], carte["niveaux"][n["niveau"]]["nom"]])
    (sortie / "grille.svg").write_text(svg_grille(carte, niv, titre), encoding="utf-8")
    (sortie / "lecture.md").write_text(lecture(mesures, niv, total, carte, titre), encoding="utf-8")
    print(f"Écrit dans {sortie} : niveaux.csv, grille.svg, lecture.md")


if __name__ == "__main__":
    main()
