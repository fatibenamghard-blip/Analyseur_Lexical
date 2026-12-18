import json

class Automate:
    def __init__(self, chemin):
        with open(chemin, encoding="utf-8") as f:
            data = json.load(f)
        self.etats = data["etats"]
        self.initial = data["etat_initial"]
        self.finaux = data["etats_finaux"]
        self.transitions = data["transitions"]