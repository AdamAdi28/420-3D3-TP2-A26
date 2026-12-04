from abc import ABC, abstractmethod


class StrategieTri(ABC):
    @abstractmethod
    def trier(self, produits: list) -> list:
        pass


class TriNom(StrategieTri):
    def trier(self, produits: list) -> list:
        return sorted(produits, key=lambda p: p.nom.lower())


class TriPrix(StrategieTri):
    def trier(self, produits: list) -> list:
        return sorted(produits, key=lambda p: p.prix_total())


class TriPopularite(StrategieTri):
    def trier(self, produits: list) -> list:
        return sorted(produits, key=lambda p: p.nb_ventes, reverse=True)


class TriSansOrdre(StrategieTri):
    """Conserve l'ordre initial si le paramètre URL est inconnu."""

    def trier(self, produits: list) -> list:
        return list(produits)
