"""Exercice 1 : Première requête GET.

Objectif : envoyer une requête, vérifier la réponse et lire du JSON.
Lancement : python ex1.py
"""
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def get_user(user_id):
    """Q3 : renvoie le dictionnaire de l'utilisateur dont l'id est user_id."""
    reponse = requests.get(f"{BASE_URL}/users/{user_id}")
    return reponse.json()


def main():
    # ---------- Q1 : première requête ----------
    reponse = requests.get(f"{BASE_URL}/users/1")
    print("Code HTTP :", reponse.status_code)  # 200 = succès
    donnees = reponse.json()
    print(donnees)
    # .json() transforme le texte JSON reçu en objet Python.
    # Un objet JSON { ... } devient un dictionnaire (dict).
    print("Type renvoyé par reponse.json() :", type(donnees).__name__)

    # ---------- Q2 : nom, e-mail et ville ----------
    print("\n--- Utilisateur n°1 ---")
    print("Nom    :", donnees["name"])
    print("E-mail :", donnees["email"])
    # La ville est rangée dans un sous-dictionnaire "address"
    print("Ville  :", donnees["address"]["city"])

    # ---------- Q3 : test de la fonction get_user ----------
    utilisateur = get_user(3)
    print("\nget_user(3) ->", utilisateur["name"])

    # ---------- Q4 : liste complète des utilisateurs ----------
    # /users renvoie une LISTE de dictionnaires : on la parcourt avec une boucle for
    print("\n--- Tous les utilisateurs ---")
    tous = requests.get(f"{BASE_URL}/users").json()
    for user in tous:
        print(f"[{user['id']}] {user['name']} – {user['company']['name']}")


if __name__ == "__main__":
    main()
