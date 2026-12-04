from flask import Flask, render_template, request
from catalogue import Catalogue

app = Flask(__name__)
catalogue = Catalogue("data/catalogue.json")


@app.route("/")
def index():
    tri = request.args.get("tri", "nom")
    affichage = request.args.get("affichage", "compact")

    # ===== AJOUTER DU CODE ICI POUR INSTANCIER VOS STRATÉGIES APRÈS LE REFACTORING =====

    from strategies_tri import TriNom, TriPrix, TriPopularite, TriSansOrdre
    from strategies_affichage import AffichageCompact, AffichageDetaille, AffichageVide

    strategies_tri = {
        "nom": TriNom,
        "prix": TriPrix,
        "popularite": TriPopularite,
    }

    strategies_affichage = {
        "compact": AffichageCompact,
        "detaille": AffichageDetaille,
    }

    strategie_tri = strategies_tri.get(tri, TriSansOrdre)()
    strategie_affichage = strategies_affichage.get(affichage, AffichageVide)()

    produits = catalogue.afficher_produits(strategie_tri, strategie_affichage)

    return render_template(
        "catalogue.html",
        produits=produits,
        tri_actif=tri,
        affichage_actif=affichage,
    )


@app.route("/produit/<int:id>")
def detail(id: int):
    produit = catalogue.obtenir(id)
    if produit is None:
        return "Produit introuvable", 404

    return render_template("produit.html", produit=produit)


if __name__ == "__main__":
    app.run(debug=True)
