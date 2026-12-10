"""Exercice 4 (Q4) : client en ligne de commande pour gérer les articles.

Utilisation :
    python blog.py lire 5
    python blog.py creer "Titre" "Contenu"
    python blog.py modifier 5 "Nouveau titre"
    python blog.py supprimer 5
"""
import sys

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
EN_TETES = {"Content-Type": "application/json; charset=UTF-8"}


def afficher(reponse):
    """Affiche le code, le contenu de la réponse et l'en-tête envoyé (Q5)."""
    print("Code HTTP :", reponse.status_code)
    print("Réponse   :", reponse.json())
    if "Content-Type" in reponse.request.headers:
        print("Content-Type envoyé :", reponse.request.headers["Content-Type"])


def erreur_usage():
    print(__doc__)
    sys.exit(1)


def main():
    # sys.argv contient les mots tapés dans le terminal :
    # ["blog.py", "lire", "5"] -> commande = "lire", arguments = ["5"]
    if len(sys.argv) < 2:
        erreur_usage()

    commande = sys.argv[1]
    arguments = sys.argv[2:]

    if commande == "lire" and len(arguments) == 1:
        reponse = requests.get(f"{BASE_URL}/posts/{arguments[0]}")

    elif commande == "creer" and len(arguments) == 2:
        article = {"title": arguments[0], "body": arguments[1], "userId": 1}
        reponse = requests.post(f"{BASE_URL}/posts", json=article, headers=EN_TETES)

    elif commande == "modifier" and len(arguments) == 2:
        reponse = requests.patch(f"{BASE_URL}/posts/{arguments[0]}",
                                 json={"title": arguments[1]}, headers=EN_TETES)

    elif commande == "supprimer" and len(arguments) == 1:
        reponse = requests.delete(f"{BASE_URL}/posts/{arguments[0]}")

    else:
        erreur_usage()

    afficher(reponse)


if __name__ == "__main__":
    main()
