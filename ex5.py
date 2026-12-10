"""Exercice 5 : Gérer les erreurs.

Objectif : rendre un script robuste face aux ressources absentes,
aux coupures réseau et aux lenteurs.
Lancement : python ex5.py

Tableau à compléter (Q6) :
+-----------------------+-------------------------------------+-------------------------------------------+
| Situation             | Exception ou code                   | Réaction du script                        |
+-----------------------+-------------------------------------+-------------------------------------------+
| Ressource introuvable | code 404 -> HTTPError               | message clair, renvoie None, pas de       |
|                       | (via raise_for_status)              | nouvel essai (réessayer ne changerait rien)|
| Serveur injoignable   | requests.exceptions.ConnectionError | nouvel essai après 1 s, 2 s... puis       |
|                       |                                     | message d'échec et renvoie None           |
| Réponse trop lente    | requests.exceptions.Timeout         | nouvel essai après 1 s, 2 s... puis       |
|                       | (timeout=2)                         | message d'échec et renvoie None           |
| Erreur serveur        | code 5xx (500, 502, 503...)         | nouvel essai après 1 s, 2 s... puis       |
|                       |                                     | message d'échec et renvoie None           |
+-----------------------+-------------------------------------+-------------------------------------------+
"""
import time

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 2  # Q4 : délai maximal (secondes) utilisé pour TOUTES les requêtes


# ---------- Q2 : get_user robuste ----------
def get_user(user_id):
    """Renvoie le dictionnaire de l'utilisateur, ou None s'il y a un problème."""
    try:
        reponse = requests.get(f"{BASE_URL}/users/{user_id}", timeout=TIMEOUT)
        reponse.raise_for_status()  # lève HTTPError si le code est 4xx ou 5xx
        return reponse.json()
    except requests.exceptions.HTTPError:
        print(f"Erreur : l'utilisateur {user_id} n'existe pas (code {reponse.status_code}).")
    except requests.exceptions.Timeout:
        print("Erreur : le serveur a mis trop de temps à répondre.")
    except requests.exceptions.ConnectionError:
        print("Erreur : impossible de joindre le serveur.")
    return None


# ---------- Q5 : appels avec nouvelles tentatives ----------
def appel_api(url, tentatives=3):
    """Fait un GET sur url et renvoie le JSON, ou None en cas d'échec.

    - erreur réseau, timeout ou code 5xx : on réessaie, en attendant 1 s, puis 2 s, puis 4 s...
    - code 4xx (ex. 404) : on abandonne tout de suite, car réessayer ne changerait rien.
    """
    attente = 1
    for numero in range(1, tentatives + 1):
        try:
            reponse = requests.get(url, timeout=TIMEOUT)

            if reponse.status_code >= 500:
                print(f"  Essai {numero} : erreur serveur {reponse.status_code}")
            elif reponse.status_code >= 400:
                print(f"  Erreur {reponse.status_code} : ressource introuvable, pas de nouvel essai.")
                return None
            else:
                return reponse.json()

        except requests.exceptions.Timeout:
            print(f"  Essai {numero} : délai dépassé")
        except requests.exceptions.ConnectionError:
            print(f"  Essai {numero} : serveur injoignable")

        if numero < tentatives:  # pas d'attente après le dernier essai
            print(f"  -> nouvel essai dans {attente} s")
            time.sleep(attente)
            attente *= 2  # 1, 2, 4...

    print(f"  Échec après {tentatives} tentatives.")
    return None


def main():
    # ---------- Q1 : ressource inexistante ----------
    reponse = requests.get(f"{BASE_URL}/users/999", timeout=TIMEOUT)
    print("Code pour /users/999 :", reponse.status_code)  # 404 (Not Found)
    print("reponse.json()       :", reponse.json())       # {} : dictionnaire vide

    # ---------- Q2 ----------
    print("\nget_user(1)   ->", get_user(1)["name"])
    print("get_user(999) ->", get_user(999))

    # ---------- Q3 : panne réseau simulée ----------
    print()
    try:
        requests.get("https://jsonplaceholder.invalid", timeout=TIMEOUT)
    except requests.exceptions.ConnectionError:
        print("ConnectionError interceptée : le serveur est injoignable.")

    # ---------- Q4 : délai dépassé ----------
    # On force un délai minuscule (0.001 s) pour provoquer volontairement un Timeout
    try:
        requests.get(f"{BASE_URL}/users", timeout=0.001)
    except requests.exceptions.Timeout:
        print("Timeout intercepté : la réponse a mis trop de temps.")

    # ---------- Q5 : tests de appel_api ----------
    print("\nappel_api sur une URL valide :")
    print("  ->", appel_api(f"{BASE_URL}/users/1")["name"])

    print("\nappel_api sur un 404 :")
    appel_api(f"{BASE_URL}/users/999")

    print("\nappel_api sur un serveur injoignable :")
    appel_api("https://jsonplaceholder.invalid")


if __name__ == "__main__":
    main()
