#!/usr/bin/env python3
# Required Notice: Copyright (c) 2026 Anuhi Lou, Shaper School (https://studio.shaper.school/SEB)
# Licence : PolyForm Noncommercial 1.0.0 (voir LICENCE-code.md).
"""Dessine les trois schémas de lecture de la carte, aux codes visuels communs.

    python3 outils/figures.py

Écrit dans carte/figures/ :
- diagonales.svg : le fait divers (un saut) et l'héritage (un trajet fécond) ;
- liminaires.svg : les relais (C, M, N) et les passages (A, I, R), avec l'irradiation d'une réforme ;
- charniere.svg : les quatre pivots de la ligne gérer, ce qui s'ouvre et ce qui casse.

Aucune dépendance : Python 3.8 ou plus suffit.
"""
import json
from pathlib import Path
from xml.sax.saxutils import escape

RACINE = Path(__file__).resolve().parent.parent
ENCRE, FOND, DOUX, ACCENT = "#1b1530", "#f2eee7", "#55546b", "#1f4fd1"
POLICE = 'font-family="Helvetica Neue, Helvetica, Arial, sans-serif"'

L, H, E, S = 128, 84, 22, 14          # cadran, espace entre cadrans (place des joints), écart des seuils
G, T = 62, 52                          # marges gauche et haute


def carte():
    return json.loads((RACINE / "carte" / "carte.json").read_text(encoding="utf-8"))


def pos(i):
    """Coin haut gauche du cadran i (0 = Transmettre, 15 = Reconnaître)."""
    col, lig = i % 4, i // 4
    return G + col * (L + E) + (S if col > 1 else 0), T + lig * (H + E) + (S if lig > 0 else 0)


def centre(i):
    x, y = pos(i)
    return x + L / 2, y + H / 2


def grille(c, titre, legende, attenues=(), forts=()):
    """Le fond commun : seize cadrans, verbes, temps, rayons, seuils. Retourne (lignes, largeur, hauteur)."""
    larg = G + 4 * L + 3 * E + S + 78
    bas = T + 4 * H + 3 * E + S
    haut = bas + 40 + 15 * len(legende) + 18
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {larg} {haut}" width="{larg}" height="{haut}" {POLICE}>',
         f'<title>{escape(titre)}</title>', f'<rect width="{larg}" height="{haut}" fill="{FOND}"/>',
         f'<text x="{G}" y="28" font-size="15" font-weight="700" fill="{ENCRE}">{escape(titre)}</text>',
         '<defs><marker id="fl" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         f'<path d="M0 0L10 5L0 10z" fill="{ENCRE}"/></marker>'
         '<marker id="fg" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         f'<path d="M0 0L10 5L0 10z" fill="{DOUX}" fill-opacity=".7"/></marker>'
         '<marker id="fa" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         f'<path d="M0 0L10 5L0 10z" fill="{ACCENT}"/></marker></defs>']
    for k, t in enumerate(c["temps"]):
        y = pos(4 * k)[1] + H / 2
        o.append(f'<text transform="translate({G - 16} {y}) rotate(-90)" text-anchor="middle" font-size="11" fill="{DOUX}">{t["nom"]}</text>')
    for k, r in enumerate(c["rayons"]):
        o.append(f'<text x="{pos(k)[0] + L / 2}" y="{bas + 18}" text-anchor="middle" font-size="11" fill="{DOUX}">{r["nom"]}</text>')
    for i, x in enumerate(c["cadrans"]):
        px, py = pos(i)
        op = ".20" if x["code"] in forts else (".07" if x["code"] in attenues else "0")
        o.append(f'<rect x="{px}" y="{py}" width="{L}" height="{H}" rx="3" fill="{ENCRE}" fill-opacity="{op}" stroke="{ENCRE}" stroke-opacity=".5"/>')
        o.append(f'<text x="{px + 9}" y="{py + 20}" font-size="12" font-weight="700" fill="{ENCRE}">{x["verbe"]}</text>')
    xs = pos(2)[0] - (E + S) / 2
    ys = pos(4)[1] - (E + S) / 2
    o.append(f'<path d="M{xs} {T - 6}V{bas + 4}M{G - 6} {ys}H{G + 4 * L + 3 * E + S + 6}" stroke="{ENCRE}" stroke-opacity=".45" '
             f'stroke-width="1.2" stroke-dasharray="5 4" fill="none"/>')
    for k, ligne in enumerate(legende):
        o.append(f'<text x="{G}" y="{bas + 42 + 15 * k}" font-size="11" fill="{DOUX}">{escape(ligne)}</text>')
    return o, larg, haut


def idx(c, code):
    return next(i for i, x in enumerate(c["cadrans"]) if x["code"] == code)


def etiquette(x, y, texte, couleur=DOUX, ancre="start", taille=10.5, gras=False):
    g = ' font-weight="700"' if gras else ""
    return f'<text x="{x}" y="{y}" text-anchor="{ancre}" font-size="{taille}"{g} fill="{couleur}">{escape(texte)}</text>'


def diagonales(c):
    se, rf, rn, tr = (idx(c, k) for k in ("Se", "Rf", "Rn", "Tr"))
    o, larg, haut = grille(c, "Deux diagonales : un saut, un trajet", [
        "En bleu, le fait divers : du cas individuel à la loi, sans passer par la cité ni le territoire.",
        "La règle l'interdit. En gris, l'héritage : d'une mémoire nationale à ce qui se transmet dans une famille,",
        "un trajet fécond tant qu'il ne saute aucune colonne."],
        attenues=("Se", "Rf", "Rn", "Tr"))
    # l'héritage : un trajet qui passe par toutes les colonnes, de Reconnaître à Transmettre
    pas = ["Rn", "Rh", "Ad", "Rg", "Fe", "Em", "Tr"]
    pts = [centre(idx(c, k)) for k in pas]
    d = "M" + " L".join(f"{x + 18:.0f} {y + 16:.0f}" for x, y in pts)
    o.append(f'<path d="{d}" fill="none" stroke="{DOUX}" stroke-opacity=".75" stroke-width="2.2" stroke-linejoin="round" marker-end="url(#fg)"/>')
    x, y = centre(rn)
    o.append(etiquette(x - 52, y + 34, "l'héritage", gras=True))
    # le fait divers : un saut de Secourir à Réformer
    (x1, y1), (x2, y2) = centre(se), centre(rf)
    o.append(f'<path d="M{x1 - 30} {y1 - 2}L{x2 - 30} {y2 + 2}" stroke="{ACCENT}" stroke-width="2.2" stroke-dasharray="7 5" marker-end="url(#fa)"/>')
    o.append(etiquette(x1 - 52, y1 + 32, "le fait divers : un saut", ACCENT, gras=True))
    return "\n".join(o + ["</svg>"])


def liminaires(c):
    o, larg, haut = grille(c, "Les espaces liminaires : ce qui relie deux cases", [
        "Entre deux temps, les relais : C consolidation, M impulsion, N inscription.",
        "Entre deux rayons, les passages : A agrégation, I institution, R représentation.",
        "En bleu, l'irradiation d'une réforme, de joint en joint : son inscription, sa mise en œuvre, son adresse citoyenne."],
        attenues=("Fo", "Ga", "Ad", "Rg", "As"), forts=("Rf",))
    relais = {0: "N", 1: "M", 2: "C"}      # sous la ligne k
    passages = ["A", "I", "R"]              # à droite de la colonne k
    for lig in range(3):
        for col in range(4):
            x, y = pos(4 * lig + col)
            yb = pos(4 * (lig + 1) + col)[1]
            o.append(f'<circle cx="{x + L / 2}" cy="{(y + H + yb) / 2}" r="8.5" fill="{FOND}" stroke="{ENCRE}" stroke-opacity=".55"/>')
            o.append(etiquette(x + L / 2, (y + H + yb) / 2 + 3.8, relais[lig], ENCRE, "middle", 10, True))
    for lig in range(4):
        for col in range(3):
            x, y = pos(4 * lig + col)
            xd = pos(4 * lig + col + 1)[0]
            o.append(f'<circle cx="{(x + L + xd) / 2}" cy="{y + H / 2 + 14}" r="8.5" fill="{FOND}" stroke="{ENCRE}" stroke-opacity=".55"/>')
            o.append(etiquette((x + L + xd) / 2, y + H / 2 + 17.8, passages[col], ENCRE, "middle", 10, True))
    # irradiation de Réformer : vers Fonder (par N), vers Garantir (par M) puis Administrer (R), Réguler (I), Assurer (A)
    def lien(a, b):
        (x1, y1), (x2, y2) = pos(idx(c, a)), pos(idx(c, b))
        if x1 == x2:                                    # même rayon : un relais, flèche verticale à droite du cadran
            xx = x1 + L - 20
            ya, yb = (y1, y2 + H) if y2 < y1 else (y1 + H, y2)
            return f'<path d="M{xx} {ya}L{xx} {yb}" stroke="{ACCENT}" stroke-width="2" marker-end="url(#fa)"/>'
        yy = y1 + H - 16                                # même temps : un passage, flèche horizontale en bas du cadran
        xa, xb = (x1, x2 + L) if x2 < x1 else (x1 + L, x2)
        return f'<path d="M{xa} {yy}L{xb} {yy}" stroke="{ACCENT}" stroke-width="2" marker-end="url(#fa)"/>'
    for a, b in (("Rf", "Fo"), ("Rf", "Ga"), ("Ga", "Ad"), ("Ad", "Rg"), ("Rg", "As")):
        o.append(lien(a, b))
    x, y = pos(idx(c, "Fo"))
    o.append(etiquette(x + 9, y + 38, "inscription", ACCENT))
    x, y = pos(idx(c, "Ad"))
    o.append(etiquette(x + 9, y + 38, "mise en œuvre", ACCENT))
    x, y = pos(idx(c, "As"))
    o.append(etiquette(x + 9, y + 38, "adresse citoyenne", ACCENT))
    x, y = pos(idx(c, "Rf"))
    o.append(etiquette(x + 9, y + 38, "une réforme", ACCENT, gras=True))
    return "\n".join(o + ["</svg>"])


def charniere(c):
    gerer = [x["code"] for x in c["cadrans"] if x["temps"] == "gérer"]
    o, larg, haut = grille(c, "La ligne gérer est une charnière", [
        "Chaque case gérer a deux bascules. En noir, vers le haut : quelque chose s'ouvre.",
        "En gris, vers le bas : quelque chose casse. Le sens n'est pas dans l'événement, il est dans celui qui le lit."], forts=tuple(gerer))
    for code in gerer:
        i = idx(c, code)
        x, y = pos(i)
        xm = x + L / 2
        yh = pos(i - 4)[1] + H
        yb = pos(i + 4)[1]
        o.append(f'<path d="M{xm - 14} {y + 2}L{xm - 14} {yh + 2}" stroke="{ENCRE}" stroke-width="2" marker-end="url(#fl)"/>')
        o.append(f'<path d="M{xm + 14} {y + H - 2}L{xm + 14} {yb - 2}" stroke="{DOUX}" stroke-opacity=".7" stroke-width="2" marker-end="url(#fg)"/>')
    xd = pos(3)[0] + L + 10
    o.append(etiquette(xd, pos(8)[1] - 6, "s'ouvre", ENCRE, taille=11, gras=True))
    o.append(etiquette(xd, pos(12)[1] - 4, "casse", DOUX, taille=11, gras=True))
    return "\n".join(o + ["</svg>"])


def main():
    c = carte()
    dossier = RACINE / "carte" / "figures"
    dossier.mkdir(exist_ok=True)
    for nom, f in (("diagonales", diagonales), ("liminaires", liminaires), ("charniere", charniere)):
        (dossier / f"{nom}.svg").write_text(f(c), encoding="utf-8")
    print(f"Schémas écrits dans {dossier}")


if __name__ == "__main__":
    main()
