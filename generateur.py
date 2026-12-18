def condition(symbole):
    """Transforme un symbole du JSON en test Python."""
    if isinstance(symbole, list):           # liste de caractères
        return f"c in {symbole!r}"
    if symbole == "lettre":
        return "c.isalpha()"
    if symbole == "chiffre":
        return "c.isdigit()"
    return f"c == {symbole!r}"              # caractère simple : =, !


def generer_etat(auto, etat):
    """Retourne le code (sous forme de texte) correspondant à un état."""
    lignes = [f"if etat == {etat!r}:"]
    trans = [t for t in auto.transitions if t["de"] == etat]

    if not trans:                           # état sans transition sortante
        lignes.append("    break")
        return "\n".join(lignes)

    for j, t in enumerate(trans):
        mot = "if" if j == 0 else "elif"
        lignes.append(f"    {mot} {condition(t['symbole'])}:")
        lignes.append(f"        etat = {t['vers']!r}")
    lignes.append("    else:")
    lignes.append("        break")
    return "\n".join(lignes)