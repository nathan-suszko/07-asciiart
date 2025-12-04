"""Exercice ASCII Art"""

#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne de caractères 
    passée en argument selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder
    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """

    # votre code ici

    if not s:
        return [ ]

    c = [s[0]]
    o = [1]

    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            o[-1] += 1
        else:
            c.append(s[i])
            o.append(1)
    return list(zip(c,o))

def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée 
    en argument selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """

    # votre code ici
    # cas de base
    if not s:
        return []
    # recherche nombre de caractères identiques au premier
    char = s[0]
    count = 1
    while count <len(s) and s[count] == char:
        count +=1
    # appel récursif
    return [(char, count)] + artcode_r(s[count:])


#### Fonction principale


def main():
    """
    Fonction principale pour tester les fonctions secondaires
    """
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
