"""Exercice 6 : mini-projet de rapport d'activité.

Le code est réparti dans deux fichiers :
- api.py     : fonctions d'appel à l'API (timeout, erreurs, nouvelles tentatives)
- rapport.py : calcul des statistiques, export CSV/JSON et résumé

Lancement : python ex6.py   (mêmes options que rapport.py : --user N, --format csv|json)
"""
from rapport import main

if __name__ == "__main__":
    main()
