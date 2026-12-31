"""Refait toutes les images du manuel, sans réseau et sans charger de modèle.

    banc-essai/llmfit/captures/lancer.sh            # toutes
    banc-essai/llmfit/captures/lancer.sh terminal   # ou : web, graphique
"""

import os
import subprocess
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

RACINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RACINE / "banc-essai/communs"))
from annoter import annoter, retirer  # noqa: E402
from graphique import page_graphique  # noqa: E402
from terminal import Terminal  # noqa: E402

IMG = RACINE / "documentations/img"
GEMMA = "google/gemma-4-26B-A4B-it"
LLMFIT = str(RACINE / "service/llmfit.sh")


def image(chemin):
    (IMG / chemin).parent.mkdir(parents=True, exist_ok=True)
    return IMG / chemin


def ouvrir():
    return Terminal(f"{LLMFIT} --memory 16380M")


def terminal(page):
    t = ouvrir()
    t.image(page, image("03-premiers-pas/01-accueil.png"),
            [(1, 1, 149, 3), (5, 0, 149, 3), (9, 5, 143, 22), (33, 0, 149, 1)])
    t.touches("C")
    t.image(page, image("05-chercher/01-filtre.png"), [(14, 63, 24, 6)], 22)
    t.touches("Escape", "/", "=" + GEMMA, "Enter")
    t.image(page, image("03-premiers-pas/02-recherche.png"), [(5, 0, 22, 3), (10, 1, 148, 1)], 14)
    t.touches("Enter")
    t.image(page, image("03-premiers-pas/03-fiche.png"), [(14, 2, 41, 1), (26, 2, 52, 3), (22, 83, 66, 6)])
    t.touches("Enter", "p", "C-u", "=16384", "Tab", "C-u", "=IQ4_XS", "Tab", "C-u", "=q8_0", "Tab")
    t.image(page, image("04-savoir/01-plan.png"), [(14, 2, 48, 3), (21, 2, 50, 2), (27, 2, 40, 4)])
    t.touches("Escape", "S", "Tab", "C-u", "=24")
    t.image(page, image("06-simuler/01-fenetre.png"), [(13, 52, 34, 1)], 25)
    t.touches("Enter")
    t.image(page, image("06-simuler/02-resultat.png"), [(2, 0, 50, 1), (11, 98, 38, 1)], 15)
    t.fermer()


def web(page):
    serveur = subprocess.Popen([LLMFIT, "--memory", "16380M", "serve", "--host", "127.0.0.1", "--port", "18787"],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        time.sleep(4)
        page.set_viewport_size({"width": 1400, "height": 1000})
        page.goto("http://127.0.0.1:18787/")
        page.get_by_text("System Summary").wait_for()
        page.wait_for_timeout(3000)
        cherche = page.get_by_placeholder("model, provider, use case")

        def prendre(nom, elements):
            page.evaluate("document.activeElement.blur()")
            annoter(page, elements)
            page.screenshot(path=str(image(nom)))
            retirer(page)

        page.set_viewport_size({"width": 1400, "height": 1130})
        prendre("08-page-web/01-accueil.png", [
            (page.get_by_placeholder("e.g. 24"), "VRAM"), (cherche, "Search"),
            (page.locator("select").nth(2), "Fit filter"), (page.locator("table tbody tr").first.locator("td").nth(1), "ligne")])
        cherche.fill(GEMMA)
        page.wait_for_timeout(2500)
        page.locator("table").first.get_by_text(GEMMA, exact=True).click()
        page.set_viewport_size({"width": 1640, "height": 1340})
        page.wait_for_timeout(1500)
        page.locator("label", has_text="KV quant").locator("input").first.fill("q8_0")
        page.get_by_role("button", name="Estimate plan").click()
        page.wait_for_timeout(2000)
        page.evaluate("document.activeElement.blur()")
        annoter(page, [(page.locator("label", has_text="Context").locator("input").last, "Context"),
                       (page.get_by_role("button", name="Estimate plan"), "Estimate plan"),
                       (page.get_by_text("Minimum hardware").first.locator(".."), "Minimum hardware")])
        cadre = page.get_by_text("Planning", exact=True).locator("..").bounding_box()
        page.screenshot(path=str(image("08-page-web/02-fiche.png")), clip={
            "x": cadre["x"] - 26, "y": cadre["y"] - 12, "width": 575, "height": 450})
    finally:
        serveur.terminate()


def graphique(page):
    page.set_viewport_size({"width": 1000, "height": 620})
    page.set_content(page_graphique())
    page.locator("svg").screenshot(path=str(image("prediction-et-mesure.png")))


with sync_playwright() as p:
    navigateur = p.chromium.launch(executable_path=os.environ.get("CHROME"), args=["--no-sandbox"])
    for nom in sys.argv[1:] or ["terminal", "web", "graphique"]:
        {"terminal": terminal, "web": web, "graphique": graphique}[nom](navigateur.new_page())
    navigateur.close()
