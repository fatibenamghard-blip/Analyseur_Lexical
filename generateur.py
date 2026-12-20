def condition(symbole):
    
    if isinstance(symbole, list):
        return f"c in {symbole!r}"
    if symbole == "lettre":
        return "c.isalpha()"
    if symbole == "chiffre":
        return "c.isdigit()"
    if symbole == "espace":
        return "c.isspace()"
    return f"c == {symbole!r}"


def generer_etat(auto, etat, premier=False):
    """Code d'un état. 'premier' = True pour le premier état (if), sinon elif."""
    mot_etat = "if" if premier else "elif"
    lignes = [f"{mot_etat} etat == {etat!r}:"]
    trans = [t for t in auto.transitions if t["de"] == etat]

    if not trans:
        lignes.append("    break")
        return "\n".join(lignes)

    for j, t in enumerate(trans):
        mot = "if" if j == 0 else "elif"
        lignes.append(f"    {mot} {condition(t['symbole'])}:")
        lignes.append(f"        etat = {t['vers']!r}")
        lignes.append("        i += 1")
        if t["vers"] in auto.finaux:
            lignes.append(f"        dernier_token, dernier_i = {auto.finaux[t['vers']]!r}, i")
    lignes.append("    else:")
    lignes.append("        break")
    return "\n".join(lignes)


def generer(auto):
    """Retourne le code complet du scanner (sous forme de texte)."""
    L = [
        "def scanner(texte):",
        "    tokens = []",
        "    pos = 0",
        "    while pos < len(texte):",
        f"        etat = {auto.initial!r}",
        "        i = pos",
        "        dernier_token, dernier_i = None, pos",
        "        while True:",
        "            c = texte[i] if i < len(texte) else '\\0'",
    ]
    for k, etat in enumerate(auto.etats):
        bloc = generer_etat(auto, etat, premier=(k == 0))
        for ligne in bloc.split("\n"):
            L.append("            " + ligne)
    L += [
        "        if dernier_token is None:",
        "            raise SyntaxError(f'Caractère inattendu {texte[pos]!r} à la position {pos}')",
        "        if dernier_token != 'ESPACE':",
        "            tokens.append((dernier_token, texte[pos:dernier_i]))",
        "        pos = dernier_i",
        "    return tokens",
    ]
    return "\n".join(L)