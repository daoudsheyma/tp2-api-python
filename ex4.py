"""Exercice 4 : Créer, modifier, supprimer (POST, PUT, PATCH, DELETE).

Lancement : python ex4.py
La question 4 (client en ligne de commande) est dans blog.py.
Rappel : JSONPlaceholder simule les écritures, rien n'est vraiment enregistré.
"""
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
# Q5 : en-tête Content-Type ajouté explicitement à toutes les requêtes d'écriture
EN_TETES = {"Content-Type": "application/json; charset=UTF-8"}


def main():
    # ---------- Q1 : POST ----------
    nouvel_article = {"title": "Mon titre", "body": "Mon contenu", "userId": 1}
    rep_post = requests.post(f"{BASE_URL}/posts", json=nouvel_article, headers=EN_TETES)
    print("POST   -> code", rep_post.status_code, "| id attribué :", rep_post.json()["id"])
    # On obtient 201 (Created) et non 200 (OK) : 201 indique précisément
    # qu'une NOUVELLE ressource a été créée sur le serveur.

    # ---------- Q2 : PUT puis PATCH ----------
    rep_put = requests.put(f"{BASE_URL}/posts/1", json={"title": "Titre remplacé"}, headers=EN_TETES)
    print("\nPUT    -> code", rep_put.status_code, "|", rep_put.json())

    rep_patch = requests.patch(f"{BASE_URL}/posts/1", json={"title": "Titre modifié"}, headers=EN_TETES)
    print("PATCH  -> code", rep_patch.status_code, "|", rep_patch.json())
    # Comparaison :
    # - PUT remplace TOUTE la ressource : comme on n'envoie que le titre,
    #   les champs "body" et "userId" disparaissent (il reste seulement "title" et "id").
    # - PATCH ne modifie QUE les champs envoyés : "body" et "userId" sont conservés.

    # ---------- Q3 : DELETE ----------
    rep_delete = requests.delete(f"{BASE_URL}/posts/1")
    print("\nDELETE -> code", rep_delete.status_code, "| corps :", rep_delete.json())
    # Code 200 et corps vide {} : la suppression a réussi.

    # ---------- Q5 : vérification de l'en-tête envoyé ----------
    print("\nContent-Type envoyé avec le PATCH :", rep_patch.request.headers["Content-Type"])


if __name__ == "__main__":
    main()
