#!/usr/bin/env python3
"""Vérifie la documentation d'un dépôt « service + banc d'essai + manuel » et affiche le nombre de points.

Installé dans banc-essai/communs/ ; la racine du dépôt est deux dossiers plus haut (ou BANC_RACINE).
Usage : uv run python banc-essai/communs/verifier_docs.py        (code de sortie 1 s'il reste au moins un point)

Contrôles (règles détaillées : references/08-verification-et-relecture.md du skill generer-banc-manuel) :

Tous les fichiers documentations/**/*.md, README.md, banc-essai/README.md :
- liens et images relatifs : cible existante ; ancres internes existantes (blocs de code et code en ligne ignorés) ;
Présentation (README.md, documentations/README.md, manuel/) :
- badges juste sous la phrase d'accueil du README : dans les dix premières lignes, avant tout tableau, code ou section ;
- ni date d'essai ni récit de mission (« essais du 24 décembre », « tout ce qui suit a été exécuté ») ;
Fichiers de documentations/ seulement :
- ton impersonnel : aucun « vous », « nous », « notre », « nos », « vos », « votre » (hors libellés cités entre « »
  et hors code) ; aucun pictogramme ni émoji ;
Partie 1 (documentations/manuel/NN-*.md) :
- numérotation continue à partir de 01 ;
- « Point de départ » dans les 15 premières lignes ;
- aucune étiquette [Vérifié] [Source] [Estimation] [À tester] (elles vont en annexe) ;
- au moins une capture par chapitre (sauf 01 et le glossaire, et sauf un chapitre qui porte la ligne
  `<!-- sans-capture : raison -->`, pour une famille sans interface : ligne de commande, API) ;
- pour chaque capture (image d'un sous-dossier de img/ ; un graphique ou un schéma se range directement dans img/) : mention « Où » avant l'image, légende « Écran : » juste après, tableau N° | Élément | Rôle ensuite ;
Partie 2 (documentations/annexes/A*.md) :
- en-tête (Objet, Prérequis, Version décrite, Statut des informations, Précautions), les quatre étiquettes citées dans
  l'en-tête, sections Sommaire, Dépannage, Sources ;
Captures et carte :
- aucune image inutilisée dans documentations/img/ (hors img/carte/, captures de repérage) ;
- documentations/annexes/carte-interface.md présent, au moins une ligne, aucune cellule vide dans la
  colonne « Manuel qui le couvre ».
"""
import os
import re
import sys
import unicodedata
from pathlib import Path

RACINE = Path(os.environ.get("BANC_RACINE") or Path(__file__).resolve().parents[2])
LIEN = re.compile(r"(!?)\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
ANCRE_HTML = re.compile(r'<a\s+(?:id|name)="([^"]+)"')
TITRE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
PRONOMS = re.compile(r"\b(vous|nous|notre|nos|vos|votre)\b", re.IGNORECASE)
ETIQUETTES = ["[Vérifié]", "[Source]", "[Estimation]", "[À tester]"]
MOIS = r"(?:janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre)"
DATE = re.compile(rf"\b(?:\d{{1,2}}(?:er)?\s+{MOIS}|20\d\d-\d\d-\d\d)\b", re.IGNORECASE)
ACTE = re.compile(r"essai|essay|exécut|relev|consult|vérifi|mesur|test|\blu(?:e?s?)\b|rendu", re.IGNORECASE)
RECIT = re.compile(r"date des essais|tout ce qui suit|a été exécuté|ont été exécuté|non essayé|pas été essayé", re.IGNORECASE)
CHAMPS = ["**Objet**", "**Prérequis**", "**Version décrite**", "**Statut des informations**", "**Précautions**"]


def slug(titre):
    t = re.sub(r"<[^>]+>", "", titre)
    t = re.sub(r"[`*_~]|\[([^\]]*)\]\([^)]*\)", lambda m: m.group(1) or "", t).strip().lower()
    t = "".join(c for c in t if c.isalnum() or c in " -_")
    return t.replace(" ", "-")


def sans_code(texte):
    """Remplace les blocs de code clôturés par des lignes vides (garde la numérotation)."""
    lignes, dedans = [], False
    for ligne in texte.split("\n"):
        if ligne.lstrip().startswith("```"):
            dedans = not dedans
            lignes.append("")
            continue
        lignes.append("" if dedans else ligne)
    return lignes


def ancres(fichier, cache={}):
    if fichier not in cache:
        vus, res = {}, set()
        for ligne in sans_code(fichier.read_text(encoding="utf-8")):
            m = TITRE.match(ligne)
            if m:
                s = slug(m.group(2))
                n = vus.get(s, 0)
                vus[s] = n + 1
                res.add(s if n == 0 else f"{s}-{n}")
            res.update(ANCRE_HTML.findall(ligne))
        cache[fichier] = res
    return cache[fichier]


def pictogramme(c):
    o = ord(c)
    return (o >= 0x2100 and unicodedata.category(c) == "So") or 0x1F000 <= o <= 0x1FAFF or 0x2600 <= o <= 0x27BF or o == 0xFE0F


def _apres(lignes, i):
    suite = []
    for ligne in lignes[i + 1:]:
        if ligne.lstrip().startswith("![") or ligne.startswith("#"):
            break
        suite.append(ligne)
    return suite


def _avant(lignes, i):
    avant = []
    for ligne in reversed(lignes[:i]):
        if ligne.lstrip().startswith("![") or ligne.startswith("#"):
            break
        avant.append(ligne)
    return avant


def _carte(chemin, rel):
    if not chemin.exists():
        return [f"{rel} absent"]
    points, entete, col, remplies = [], None, None, 0
    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in ligne.strip().strip("|").split("|")] if ligne.startswith("|") else None
        if not cells:
            entete = None
            continue
        if entete is None:
            entete = cells
            col = next((k for k, c in enumerate(cells) if "Manuel qui le couvre" in c), None)
            continue
        if set("".join(cells)) <= set("-: "):
            continue
        if col is None:
            continue
        remplies += 1
        if col >= len(cells) or not cells[col]:
            points.append(f"{rel} ligne sans manuel : {cells[0]}")
    if not remplies:
        points.append(f"{rel} carte vide : aucune page ni commande relevée")
    return points


def manuel_et_captures():
    """Partie 1 (manuel/NN-*.md), captures et carte de l'interface."""
    points = []
    sol = RACINE / "documentations"
    utilisees = set()
    for f in sorted(sol.rglob("*.md")):
        for ligne in sans_code(f.read_text(encoding="utf-8")):
            for img, _, cible in LIEN.findall(ligne):
                if img:
                    utilisees.add((f.parent / cible.partition("#")[0]).resolve())
    chapitres = sorted(f for f in (sol / "manuel").glob("*.md") if re.match(r"\d\d-", f.name))
    numeros = [int(f.name[:2]) for f in chapitres]
    if numeros != list(range(1, len(numeros) + 1)):
        points.append(f"documentations/manuel numérotation non continue à partir de 01 : {numeros}")
    for f in chapitres:
        r = f.relative_to(RACINE)
        lignes = sans_code(f.read_text(encoding="utf-8"))
        if "Point de départ" not in "\n".join(lignes[:15]):
            points.append(f"{r} partie 1 : « Point de départ » absent de l'en-tête")
        for e in ETIQUETTES:
            if e in "\n".join(lignes):
                points.append(f"{r} partie 1 : étiquette {e} interdite (à placer en annexe)")
        images = [i for i, ligne in enumerate(lignes) if ligne.lstrip().startswith("![")]
        sans_capture = any("<!-- sans-capture" in ligne for ligne in f.read_text(encoding="utf-8").split("\n"))
        if not images and not sans_capture and not f.name.startswith("01-") and "glossaire" not in f.name:
            points.append(f"{r} captures : aucune capture d'écran")
        for i in images:
            if re.search(r"\]\(\.\./img/[^/)]+\)", lignes[i]):  # graphique ou schéma, rangé directement dans img/
                continue
            suite = _apres(lignes, i)
            premiere = next((ligne for ligne in suite if ligne.strip()), "")
            if not premiere.lstrip("*_ ").startswith("Écran"):
                points.append(f"{r}:{i + 1} captures : légende « Écran : » absente sous l'image")
            if not any(re.match(r"\|\s*N°\s*\|", ligne) for ligne in suite):
                points.append(f"{r}:{i + 1} captures : image sans tableau N° | Élément | Rôle")
            if not any(re.search(r"(\*|_)Où(\*|_)|\*\*Où\*\*", ligne) for ligne in _avant(lignes, i)):
                points.append(f"{r}:{i + 1} captures : mention « Où » absente avant l'image")
    points += _carte(sol / "annexes/carte-interface.md", "documentations/annexes/carte-interface.md")
    img = sol / "img"
    if img.is_dir():
        for i in sorted(img.rglob("*.png")):
            if i.resolve() not in utilisees and i.relative_to(img).parts[0] != "carte":  # repérage de la carte
                points.append(f"{i.relative_to(RACINE)} captures : image inutilisée")
    return points


def presentation():
    """Accueil et ton : mêmes règles pour tous les dépôts d'une série (references/02-arborescence.md)."""
    points = []
    readme = RACINE / "README.md"
    if readme.exists():
        lignes = readme.read_text(encoding="utf-8").split("\n")
        badge = next((i for i, x in enumerate(lignes, 1) if "img.shields.io" in x), None)
        autre = next((i for i, x in enumerate(lignes, 1) if x.startswith(("## ", "|", "```"))
                      or (x.startswith("![") and "img.shields.io" not in x)), len(lignes) + 1)
        if badge is None:
            points.append("README.md présentation : aucun badge")
        elif badge > 10 or badge > autre:
            points.append(f"README.md:{badge} présentation : badges trop bas, à placer sous la phrase d'accueil")
    docs = RACINE / "documentations"
    for f in [readme, docs / "README.md", *sorted((docs / "manuel").glob("*.md"))]:
        if not f.exists():
            continue
        for i, ligne in enumerate(sans_code(f.read_text(encoding="utf-8")), 1):
            texte = re.sub(r"`[^`]*`|\]\([^)]*\)", "", ligne)
            m = RECIT.search(texte) or (DATE.search(texte) if ACTE.search(texte) else None)
            if m:
                points.append(f"{f.relative_to(RACINE)}:{i} ton : « {m.group(0)} », à garder pour l'annexe A6 ou le journal")
    return points


def main():
    fichiers = sorted(RACINE.glob("documentations/**/*.md")) + [
        f for f in [RACINE / "README.md", RACINE / "banc-essai/README.md"] if f.exists()]
    points = []
    for f in fichiers:
        rel = f.relative_to(RACINE)
        lignes = sans_code(f.read_text(encoding="utf-8"))
        dans_docs = rel.parts[0] == "documentations"
        for i, ligne in enumerate(lignes, 1):
            sans_inline = re.sub(r"`[^`]*`", "", ligne)
            for _img, _, cible in LIEN.findall(sans_inline):
                if re.match(r"^[a-z]+:", cible):
                    continue
                chemin, _, ancre = cible.partition("#")
                dest = (f.parent / chemin).resolve() if chemin else f
                if chemin and not dest.exists():
                    points.append(f"{rel}:{i} lien cassé : {cible}")
                elif ancre and dest.suffix == ".md" and ancre not in ancres(dest):
                    points.append(f"{rel}:{i} ancre absente : {cible}")
            if dans_docs:
                for m in PRONOMS.finditer(re.sub(r"«[^»]*»", "", sans_inline)):  # libellés cités tels quels
                    points.append(f"{rel}:{i} ton : « {m.group(0)} »")
                for c in ligne:
                    if pictogramme(c):
                        points.append(f"{rel}:{i} pictogramme : U+{ord(c):04X}")
                        break
        if dans_docs and re.match(r"A\d", f.name):
            texte = "\n".join(lignes)
            entete = texte[:3000]
            for ch in CHAMPS:
                if ch not in entete:
                    points.append(f"{rel} en-tête : champ {ch} absent")
            for e in ETIQUETTES:
                if e not in entete:
                    points.append(f"{rel} en-tête : étiquette {e} absente")
            for s in ("## Sommaire", "## Dépannage", "## Sources"):
                if s not in texte:
                    points.append(f"{rel} section « {s[3:]} » absente")
    points += manuel_et_captures()
    points += presentation()
    for p in points:
        print(p)
    print(f"{len(points)} point(s) sur {len(fichiers)} fichier(s)")
    return 1 if points else 0


if __name__ == "__main__":
    sys.exit(main())
