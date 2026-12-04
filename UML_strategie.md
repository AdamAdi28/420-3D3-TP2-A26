# Diagramme UML — Patron Stratégie

```mermaid
classDiagram
    direction TB

    class Catalogue {
        +afficher_produits(tri: StrategieTri, affichage: StrategieAffichage) list
    }

    class StrategieTri {
        <<abstract>>
        +trier(produits: list) list
    }

    class StrategieAffichage {
        <<abstract>>
        +afficher(produits: list) list
        #_donnees_communes(produit) dict
    }

    class TriNom {
        +trier(produits: list) list
    }

    class TriPrix {
        +trier(produits: list) list
    }

    class TriPopularite {
        +trier(produits: list) list
    }

    class TriSansOrdre {
        +trier(produits: list) list
    }

    class AffichageCompact {
        +afficher(produits: list) list
    }

    class AffichageDetaille {
        +afficher(produits: list) list
    }

    class AffichageVide {
        +afficher(produits: list) list
    }

    StrategieTri <|-- TriNom
    StrategieTri <|-- TriPrix
    StrategieTri <|-- TriPopularite
    StrategieTri <|-- TriSansOrdre

    StrategieAffichage <|-- AffichageCompact
    StrategieAffichage <|-- AffichageDetaille
    StrategieAffichage <|-- AffichageVide

    Catalogue ..> StrategieTri : utilise
    Catalogue ..> StrategieAffichage : utilise
```