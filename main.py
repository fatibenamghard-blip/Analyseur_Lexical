from automate import Automate
from generateur import generer

auto = Automate("automate.json")

# 1) Générer le fichier scanner.py
with open("scanner.py", "w", encoding="utf-8") as f:
    f.write(generer(auto))
print("scanner.py généré")

# 2) L'utiliser sur un texte
from scanner import scanner
print(scanner("x1 = 3.14 >= _a;"))