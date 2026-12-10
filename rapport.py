"""Exercice 6 : rapport d'activité des utilisateurs de JSONPlaceholder.

Utilisation :
    python rapport.py                  -> rapport.csv et rapport.json pour tous les utilisateurs
    python rapport.py --user 3         -> rapport d'un seul utilisateur
    python rapport.py --format csv     -> un seul format (csv ou json)

Requêtes HTTP : 5 au total (une par route), hors nouvelles tentatives en cas de panne.
Aucun identifiant ni nombre d'utilisateurs n'est écrit en dur.
"""
import argparse
import csv
import json
import sys

import api

COLONNES = ["id", "nom", "ville", "articles", "commentaires_recus",
            "taches", "taux_termine", "albums"]


def compter(elements, cle):
    """Compte combien d'éléments ont chaque valeur de cle.

    Exemple : compter(posts, "userId") -> {1: 10, 2: 10, ...}
    """
    resultat = {}
    for e in elements:
        resultat[e[cle]] = resultat.get(e[cle], 0) + 1
    return resultat


def construire_lignes(donnees):
    """Calcule les statistiques : une ligne (dictionnaire) par utilisateur."""
    nb_articles = compter(donnees["posts"], "userId")
    nb_taches = compter(donnees["todos"], "userId")
    nb_albums = compter(donnees["albums"], "userId")
    nb_terminees = compter([t for t in donnees["todos"] if t["completed"]], "userId")

    # Un commentaire est lié à un article (postId), et l'article à son auteur (userId)
    auteur_article = {p["id"]: p["userId"] for p in donnees["posts"]}
    nb_commentaires = {}
    for c in donnees["comments"]:
        auteur = auteur_article[c["postId"]]
        nb_commentaires[auteur] = nb_commentaires.get(auteur, 0) + 1

    lignes = []
    for user in donnees["users"]:
        uid = user["id"]
        taches = nb_taches.get(uid, 0)
        taux = round(100 * nb_terminees.get(uid, 0) / taches, 1) if taches > 0 else 0.0
        lignes.append({
            "id": uid,
            "nom": user["name"],
            "ville": user["address"]["city"],
            "articles": nb_articles.get(uid, 0),
            "commentaires_recus": nb_commentaires.get(uid, 0),
            "taches": taches,
            "taux_termine": taux,
            "albums": nb_albums.get(uid, 0),
        })

    # Tri par commentaires reçus décroissant (le "-" inverse l'ordre), puis par id
    lignes.sort(key=lambda ligne: (-ligne["commentaires_recus"], ligne["id"]))
    return lignes


def ecrire_csv(lignes, nom_fichier="rapport.csv"):
    with open(nom_fichier, "w", newline="", encoding="utf-8") as f:
        ecrivain = csv.DictWriter(f, fieldnames=COLONNES)
        ecrivain.writeheader()
        ecrivain.writerows(lignes)
    print(f"{nom_fichier} créé ({len(lignes)} ligne(s)).")


def ecrire_json(lignes, nom_fichier="rapport.json"):
    with open(nom_fichier, "w", encoding="utf-8") as f:
        # indent=4 : fichier lisible ; ensure_ascii=False : garde les accents
        json.dump(lignes, f, indent=4, ensure_ascii=False)
    print(f"{nom_fichier} créé ({len(lignes)} entrée(s)).")


def afficher_resume(lignes):
    """Utilisateur le plus actif, taux moyen et nombre de requêtes."""
    # Score d'activité choisi : articles + tâches terminées + albums
    # (les commentaires reçus ne sont pas comptés : ils viennent des autres)
    def score(ligne):
        terminees = round(ligne["taches"] * ligne["taux_termine"] / 100)
        return ligne["articles"] + terminees + ligne["albums"]

    meilleur_score = max(score(l) for l in lignes)
    plus_actifs = [l["nom"] for l in lignes if score(l) == meilleur_score]
    moyenne = sum(l["taux_termine"] for l in lignes) / len(lignes)

    print("\n========== Résumé ==========")
    print(f"Plus actif(s) (score {meilleur_score}) : {', '.join(plus_actifs)}")
    print(f"Taux moyen de tâches terminées : {moyenne:.1f} %")
    print(f"Requêtes HTTP envoyées : {api.compteur_requetes}")


def main():
    parser = argparse.ArgumentParser(description="Rapport d'activité JSONPlaceholder")
    parser.add_argument("--user", type=int, help="id d'un seul utilisateur")
    parser.add_argument("--format", choices=["csv", "json"], help="un seul format d'export")
    options = parser.parse_args()

    # Si l'API est injoignable, on s'arrête proprement avec un message
    try:
        donnees = api.charger_tout()
    except api.APIIndisponible as erreur:
        print(f"Rapport impossible, l'API ne répond pas : {erreur}")
        sys.exit(1)

    lignes = construire_lignes(donnees)

    if options.user is not None:
        lignes = [l for l in lignes if l["id"] == options.user]
        if not lignes:
            print(f"Aucun utilisateur n'a l'id {options.user}.")
            sys.exit(1)

    if options.format != "json":
        ecrire_csv(lignes)
    if options.format != "csv":
        ecrire_json(lignes)

    afficher_resume(lignes)


if __name__ == "__main__":
    main()
