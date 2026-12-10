"""Exercice 2 : Paramètres de requête et filtrage.

Objectif : filtrer côté serveur avec des paramètres d'URL, puis côté script.
Lancement : python ex2.py
"""
import time

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def taux_methode_a():
    """Méthode a) : une requête filtrée par utilisateur (10 appels)."""
    taux = {}
    for user_id in range(1, 11):
        taches = requests.get(f"{BASE_URL}/todos", params={"userId": user_id}).json()
        nb_terminees = len([t for t in taches if t["completed"]])
        taux[user_id] = round(100 * nb_terminees / len(taches), 1)
    return taux


def taux_methode_b():
    """Méthode b) : une seule requête /todos, puis regroupement en Python."""
    taches = requests.get(f"{BASE_URL}/todos").json()

    total = {}       # user_id -> nombre de tâches
    terminees = {}   # user_id -> nombre de tâches terminées
    for t in taches:
        uid = t["userId"]
        total[uid] = total.get(uid, 0) + 1
        if t["completed"]:
            terminees[uid] = terminees.get(uid, 0) + 1

    taux = {}
    for uid in sorted(total):
        taux[uid] = round(100 * terminees.get(uid, 0) / total[uid], 1)
    return taux


def main():
    # ---------- Q1 : URL réellement appelée ----------
    reponse = requests.get(f"{BASE_URL}/todos", params={"userId": 3, "completed": "true"})
    print("URL appelée :", reponse.url)
    # -> https://jsonplaceholder.typicode.com/todos?userId=3&completed=true

    # ---------- Q2 : tâches de l'utilisateur n°5 ----------
    taches_5 = requests.get(f"{BASE_URL}/todos", params={"userId": 5}).json()
    nb_faites = len([t for t in taches_5 if t["completed"]])
    nb_pas_faites = len(taches_5) - nb_faites
    print(f"\nUtilisateur 5 : {nb_faites} tâches terminées, {nb_pas_faites} non terminées")

    # ---------- Q3 : pourcentage par utilisateur, deux méthodes ----------
    debut = time.perf_counter()
    resultat_a = taux_methode_a()
    temps_a = time.perf_counter() - debut

    debut = time.perf_counter()
    resultat_b = taux_methode_b()
    temps_b = time.perf_counter() - debut

    print("\nPourcentage de tâches terminées par utilisateur :")
    for uid, taux in resultat_b.items():
        print(f"  Utilisateur {uid:>2} : {taux:5.1f} %")
    print("Les deux méthodes donnent le même résultat :", resultat_a == resultat_b)

    print(f"\nMéthode a) (10 requêtes) : {temps_a:.3f} s")
    print(f"Méthode b) (1 requête)   : {temps_b:.3f} s")
    # Explication de l'écart :
    # Chaque requête HTTP demande un aller-retour sur le réseau, qui prend beaucoup plus
    # de temps que le calcul en Python. La méthode a) subit ce délai 10 fois, alors que la
    # méthode b) ne le subit qu'une fois et fait ensuite le regroupement en mémoire.

    # ---------- Q4 : articles 11 à 20 (page 2, 10 par page) ----------
    reponse = requests.get(f"{BASE_URL}/posts", params={"_page": 2, "_limit": 10})
    print("\nURL :", reponse.url)
    for article in reponse.json():
        print(f"  [{article['id']}] {article['title']}")


if __name__ == "__main__":
    main()
