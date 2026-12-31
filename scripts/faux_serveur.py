"""Faux serveur de modèle : montre la mécanique de `llmfit bench` sans rien charger sur la carte.

Ses chiffres ne mesurent rien. Il répond après 0,5 s en annonçant 50 jetons.
"""

import json
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Faux(BaseHTTPRequestHandler):
    def envoyer(self, corps):
        donnees = json.dumps(corps).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(donnees)))
        self.end_headers()
        self.wfile.write(donnees)

    def do_GET(self):
        self.envoyer({"object": "list", "data": [{"id": "faux-modele", "object": "model"}]})

    def do_POST(self):
        self.rfile.read(int(self.headers.get("Content-Length", 0)))
        time.sleep(0.5)
        self.envoyer({
            "choices": [{"message": {"role": "assistant", "content": "faux"}}],
            "usage": {"prompt_tokens": 20, "completion_tokens": 50},
        })

    def log_message(self, *args):
        pass


ThreadingHTTPServer(("127.0.0.1", 18790), Faux).serve_forever()
