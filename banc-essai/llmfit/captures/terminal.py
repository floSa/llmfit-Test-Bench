"""Pilote l'interface en terminal de llmfit dans tmux et la rend en image, couleurs comprises.

Terminal(commande).touches(...) envoie des touches ; .image(page, chemin, cadres) prend l'écran et numérote les
cadres [(ligne, colonne, largeur, hauteur)], comptés en caractères à partir de 0.
"""

import html
import re
import subprocess
import tempfile
import time

LARGEUR, HAUTEUR = 150, 34
PALETTE = ["#1e1e2e", "#f38ba8", "#a6e3a1", "#f9e2af", "#89b4fa", "#f5c2e7", "#94e2d5", "#cdd6f4",
           "#7f849c", "#f38ba8", "#a6e3a1", "#f9e2af", "#89b4fa", "#f5c2e7", "#94e2d5", "#ffffff"]
FOND, TEXTE = "#181825", "#cdd6f4"
CELLULE = (9, 20)  # largeur et hauteur d'un caractère, en pixels


def couleur_256(n):
    if n < 16:
        return PALETTE[n]
    if n >= 232:
        g = 8 + (n - 232) * 10
        return f"rgb({g},{g},{g})"
    n -= 16
    return "rgb({},{},{})".format(*(0 if c == 0 else 55 + 40 * c for c in (n // 36, n // 6 % 6, n % 6)))


def appliquer(style, codes):
    codes = [int(c or 0) for c in codes.split(";")]
    while codes:
        c = codes.pop(0)
        if c == 0:
            style.clear()
        elif c == 1:
            style["gras"] = True
        elif c == 7:
            style["inverse"] = True
        elif c in (22, 27):
            style.pop("gras" if c == 22 else "inverse", None)
        elif c in (39, 49):
            style.pop("encre" if c == 39 else "fond", None)
        elif c in (38, 48):
            cle = "encre" if c == 38 else "fond"
            if codes.pop(0) == 5:
                style[cle] = couleur_256(codes.pop(0))
            else:
                style[cle] = "rgb({},{},{})".format(*(codes.pop(0) for _ in range(3)))
        elif 30 <= c <= 37 or 90 <= c <= 97:
            style["encre"] = PALETTE[c - 30 if c < 90 else c - 82]
        elif 40 <= c <= 47 or 100 <= c <= 107:
            style["fond"] = PALETTE[c - 40 if c < 100 else c - 92]


def en_html(ecran, cadres):
    """Une case par caractère : les bordures restent alignées quelle que soit la police."""
    l, h = CELLULE
    cases, style = [], {}
    for y, ligne in enumerate(ecran.split("\n")[:HAUTEUR]):
        x = 0
        for codes, car in re.findall(r"\x1b\[([\d;]*)m|([^\x1b])", ligne):
            if not car:
                appliquer(style, codes)
                continue
            encre, fond = style.get("encre", TEXTE), style.get("fond")
            if style.get("inverse"):
                encre, fond = fond or FOND, encre
            if car != " " or fond:
                cases.append(f'<i style="left:{x * l}px;top:{y * h}px;color:{encre};'
                             + (f"background:{fond};" if fond else "")
                             + ("font-weight:700;" if style.get("gras") else "") + f'">{html.escape(car)}</i>')
            x += 1
    for n, (ligne, colonne, largeur, hauteur) in enumerate(cadres, 1):
        x, y = colonne * l, ligne * h
        cases.append(f'<b class="cadre" style="left:{x - 3}px;top:{y - 2}px;width:{largeur * l}px;'
                     f'height:{hauteur * h - 2}px"></b><b class="n" style="left:{x + largeur * l - 16}px;'
                     f'top:{y - 14}px">{n}</b>')
    return f"""<meta charset="utf-8"><style>body{{margin:0;background:{FOND}}}
#t{{position:relative;margin:16px;width:{LARGEUR * l}px;height:{HAUTEUR * h}px;font:15px/{h}px 'DejaVu Sans Mono',monospace}}
i{{position:absolute;width:{l}px;height:{h}px;font-style:normal;white-space:pre;overflow:visible}}
.cadre{{position:absolute;border:3px solid #e10600;border-radius:6px}}
.n{{position:absolute;width:26px;height:26px;border-radius:50%;background:#e10600;color:#fff;box-shadow:0 0 0 2px #fff;
font:bold 15px/26px sans-serif;text-align:center}}</style><div id="t">{''.join(cases)}</div>"""


class Terminal:
    def __init__(self, commande):
        self.dossier = tempfile.TemporaryDirectory()  # chemin court : la prise de tmux est limitée en longueur
        self.tmux("-f", "/dev/null", "new-session", "-d", "-s", "t", "-x", str(LARGEUR), "-y", str(HAUTEUR), commande)
        time.sleep(5)

    def tmux(self, *arguments):
        return subprocess.run(["tmux", "-S", f"{self.dossier.name}/s", *arguments], capture_output=True, text=True,
                              check=True).stdout

    def touches(self, *touches, attente=1.5):
        for t in touches:
            self.tmux("send-keys", "-t", "t", *(["-l", t[1:]] if t.startswith("=") else [t]))
            time.sleep(0.6)
        time.sleep(attente)

    def texte(self):
        return self.tmux("capture-pane", "-p", "-t", "t")

    def image(self, page, chemin, cadres=(), lignes=HAUTEUR):
        page.set_viewport_size({"width": LARGEUR * CELLULE[0] + 32, "height": HAUTEUR * CELLULE[1] + 32})
        page.set_content(en_html(self.tmux("capture-pane", "-e", "-p", "-t", "t"), cadres))
        page.screenshot(path=str(chemin), clip={"x": 0, "y": 0, "width": LARGEUR * CELLULE[0] + 32,
                                                 "height": lignes * CELLULE[1] + 32})

    def fermer(self):
        self.tmux("kill-server")
        self.dossier.cleanup()
