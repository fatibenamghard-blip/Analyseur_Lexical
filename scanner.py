def scanner(texte):
    tokens = []
    pos = 0
    while pos < len(texte):
        etat = 'q0'
        i = pos
        dernier_token, dernier_i = None, pos
        while True:
            c = texte[i] if i < len(texte) else '\0'
            if etat == 'q0':
                if c.isalpha():
                    etat = 'q1'
                    i += 1
                    dernier_token, dernier_i = 'IDENTIFIANT', i
                elif c.isdigit():
                    etat = 'q2'
                    i += 1
                    dernier_token, dernier_i = 'NOMBRE_ENTIER', i
                elif c == '_':
                    etat = 'q1'
                    i += 1
                    dernier_token, dernier_i = 'IDENTIFIANT', i
                elif c in ['+', '-', '*', '/']:
                    etat = 'q3'
                    i += 1
                    dernier_token, dernier_i = 'OPERATEUR_ARITH', i
                elif c in ['(', ')', '{', '}', ';', ',']:
                    etat = 'q4'
                    i += 1
                    dernier_token, dernier_i = 'SEPARATEUR', i
                elif c in ['<', '>']:
                    etat = 'q5'
                    i += 1
                    dernier_token, dernier_i = 'COMPARAISON', i
                elif c == '=':
                    etat = 'q7'
                    i += 1
                    dernier_token, dernier_i = 'AFFECTATION', i
                elif c == '!':
                    etat = 'q8'
                    i += 1
                elif c.isspace():
                    etat = 'q9'
                    i += 1
                    dernier_token, dernier_i = 'ESPACE', i
                else:
                    break
            elif etat == 'q1':
                if c.isalpha():
                    etat = 'q1'
                    i += 1
                    dernier_token, dernier_i = 'IDENTIFIANT', i
                elif c.isdigit():
                    etat = 'q1'
                    i += 1
                    dernier_token, dernier_i = 'IDENTIFIANT', i
                elif c == '_':
                    etat = 'q1'
                    i += 1
                    dernier_token, dernier_i = 'IDENTIFIANT', i
                else:
                    break
            elif etat == 'q2':
                if c.isdigit():
                    etat = 'q2'
                    i += 1
                    dernier_token, dernier_i = 'NOMBRE_ENTIER', i
                elif c == '.':
                    etat = 'q10'
                    i += 1
                else:
                    break
            elif etat == 'q3':
                break
            elif etat == 'q4':
                break
            elif etat == 'q5':
                if c == '=':
                    etat = 'q6'
                    i += 1
                    dernier_token, dernier_i = 'COMPARAISON', i
                else:
                    break
            elif etat == 'q6':
                break
            elif etat == 'q7':
                if c == '=':
                    etat = 'q6'
                    i += 1
                    dernier_token, dernier_i = 'COMPARAISON', i
                else:
                    break
            elif etat == 'q8':
                if c == '=':
                    etat = 'q6'
                    i += 1
                    dernier_token, dernier_i = 'COMPARAISON', i
                else:
                    break
            elif etat == 'q9':
                if c.isspace():
                    etat = 'q9'
                    i += 1
                    dernier_token, dernier_i = 'ESPACE', i
                else:
                    break
            elif etat == 'q10':
                if c.isdigit():
                    etat = 'q11'
                    i += 1
                    dernier_token, dernier_i = 'NOMBRE_DECIMAL', i
                else:
                    break
            elif etat == 'q11':
                if c.isdigit():
                    etat = 'q11'
                    i += 1
                    dernier_token, dernier_i = 'NOMBRE_DECIMAL', i
                else:
                    break
        if dernier_token is None:
            raise SyntaxError(f'Caractère inattendu {texte[pos]!r} à la position {pos}')
        if dernier_token != 'ESPACE':
            tokens.append((dernier_token, texte[pos:dernier_i]))
        pos = dernier_i
    return tokens