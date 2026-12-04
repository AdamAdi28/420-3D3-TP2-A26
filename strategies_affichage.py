
from abc import ABC, abstractmethod


class StrategieAffichage(ABC):
    @abstractmethod
    def afficher(self, produits: list) -> list[dict]:
        pass

    def _donnees_communes(self, produit) -> dict:
        return {
            "id": produit.id,
            "nom": produit.nom,
            "prix_total": produit.prix_total(),
            "image_url": produit.image_url,
            "est_bundle": produit.est_bundle(),
        }


class AffichageCompact(StrategieAffichage):
    def afficher(self, produits: list) -> list[dict]:
        return [self._donnees_communes(p) for p in produits]


class AffichageDetaille(StrategieAffichage):
    def afficher(self, produits: list) -> list[dict]:
        resultat = []

        for p in produits:
            donnees = self._donnees_communes(p)
            donnees["description"] = p.description
            donnees["nb_ventes"] = p.nb_ventes

            if p.est_bundle():
                donnees["nb_items"] = p.nb_items()

            resultat.append(donnees)

        return resultat


class AffichageVide(StrategieAffichage):
    """Conserve le comportement initial si le paramètre URL est inconnu."""

    def afficher(self, produits: list) -> list[dict]:
        return []
