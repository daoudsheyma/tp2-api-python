"""Exercice 3 : Combiner plusieurs ressources.

Objectif : relier les données de plusieurs routes, comme une jointure SQL.
Lancement : python ex3.py

Optimisation (Q4) : chaque route n'est appelée qu'une seule fois.
-> Nombre total de requêtes HTTP envoyées par ce script : 3
   (/users, /posts et /comments).
Sans optimisation, on appellerait par exemple /posts/{id}/comments pour chacun
des 100 articles, soit plus de 100 requêtes.
"""
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# ---------- Chargement des données (3 requêtes en tout) ----------
users = requests.get(f"{BASE_URL}/users").json()        # requête 1
posts = requests.get(f"{BASE_URL}/posts").json()        # requête 2
comments = requests.get(f"{BASE_URL}/comments").json()  # requête 3

# ---------- Dictionnaires de correspondance (les "jointures") ----------
nom_par_user = {u["id"]: u["name"] for u in users}   # id utilisateur -> nom
article_par_id = {p["id"]: p for p in posts}         # id article -> article

nb_comments_par_article = {}  # id article -> nombre de commentaires
for c in comments:
    pid = c["postId"]
    nb_comments_par_article[pid] = nb_comments_par_article.get(pid, 0) + 1


# ---------- Q1 ----------
def afficher_article(post_id):
    """Affiche le titre, l'auteur et le nombre de commentaires d'un article."""
    article = article_par_id[post_id]
    print(f"Titre   : {article['title']}")
    print(f"Auteur  : {nom_par_user[article['userId']]}")
    print(f"Comment.: {nb_comments_par_article.get(post_id, 0)}")


def main():
    print("--- Q1 : article n°1 ---")
    afficher_article(1)

    # ---------- Q2 : utilisateur le plus commenté ----------
    total_par_user = {}  # id utilisateur -> commentaires reçus sur ses articles
    for p in posts:
        uid = p["userId"]
        total_par_user[uid] = total_par_user.get(uid, 0) + nb_comments_par_article.get(p["id"], 0)

    maximum = max(total_par_user.values())
    gagnants = [nom_par_user[uid] for uid, total in total_par_user.items() if total == maximum]
    print("\n--- Q2 : utilisateur dont les articles ont reçu le plus de commentaires ---")
    print(f"{', '.join(gagnants)} : {maximum} commentaires")
    # Remarque : dans JSONPlaceholder, chaque utilisateur a 10 articles et chaque article
    # 5 commentaires. Tous les utilisateurs sont donc à égalité avec 50 commentaires.

    # ---------- Q3 : domaines des commentateurs de l'utilisateur n°1 ----------
    articles_user_1 = {p["id"] for p in posts if p["userId"] == 1}
    domaines = set()  # un set supprime automatiquement les doublons
    for c in comments:
        if c["postId"] in articles_user_1:
            domaines.add(c["email"].split("@")[1])  # partie après le @

    print("\n--- Q3 : domaines des commentateurs de l'utilisateur 1 ---")
    for domaine in sorted(domaines):
        print(" ", domaine)


if __name__ == "__main__":
    main()
