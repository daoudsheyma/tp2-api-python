"""Module api.py (exercice 6) : fonctions d'appel à JSONPlaceholder.

Reprend la gestion des erreurs de l'exercice 5 : timeout, nouvelles tentatives
avec attente croissante sur les erreurs réseau et 5xx, abandon immédiat sur un 4xx.
"""
import time

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 2

# Nombre de requêtes HTTP réellement envoyées (affiché dans le résumé du rapport)
compteur_requetes = 0


class APIIndisponible(Exception):
    """Levée quand l'API ne peut pas fournir les données demandées."""


def get(route, tentatives=3):
    """Fait un GET sur BASE_URL + route et renvoie le JSON.

    Lève APIIndisponible si la ressource n'existe pas ou si tous les essais échouent.
    """
    global compteur_requetes
    url = BASE_URL + route
    attente = 1
    probleme = ""

    for numero in range(1, tentatives + 1):
        try:
            compteur_requetes += 1
            reponse = requests.get(url, timeout=TIMEOUT)
            if reponse.status_code < 400:
                return reponse.json()
            if reponse.status_code < 500:
                # 4xx : inutile de réessayer
                raise APIIndisponible(f"{url} : erreur {reponse.status_code}")
            probleme = f"erreur serveur {reponse.status_code}"
        except requests.exceptions.Timeout:
            probleme = "délai dépassé"
        except requests.exceptions.ConnectionError:
            probleme = "serveur injoignable"

        if numero < tentatives:
            time.sleep(attente)
            attente *= 2  # 1 s, 2 s, 4 s...

    raise APIIndisponible(f"{url} : {probleme} ({tentatives} tentatives)")


def charger_tout():
    """Récupère les 5 ressources du rapport : une seule requête par route."""
    routes = ["users", "posts", "comments", "todos", "albums"]
    return {route: get(f"/{route}") for route in routes}
