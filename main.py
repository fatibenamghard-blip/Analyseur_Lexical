from automate import Automate
from generateur import generer_etat

auto = Automate("automate.json")

print(generer_etat(auto, "q0"))
print()
print(generer_etat(auto, "q5"))