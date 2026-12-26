import json
from collections import namedtuple
from dataclasses import FrozenInstanceError, asdict, dataclass, replace


@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    @classmethod
    def from_json(cls, chaine):
        return cls(**json.loads(chaine))

    def promo(self, prix_reduit):
        """Retourne un nouveau livre avec le prix réduit."""
        if not 0 <= prix_reduit < self.prix:
            raise ValueError("Le prix réduit doit être inférieur au prix.")
        return replace(self, prix=prix_reduit)

    def __lt__(self, autre):
        if not isinstance(autre, Livre):
            return NotImplemented
        return self.prix < autre.prix


LivreTuple = namedtuple("LivreTuple", "titre auteur annee prix")


if __name__ == "__main__":
    livre = Livre("1984", "George Orwell", 1949, 9.90)
    print(livre.to_json())

    solde = livre.promo(7.50)
    print("Original :", livre.prix, "| Promo :", solde.prix)
    print("Rechargé identique :", Livre.from_json(livre.to_json()) == livre)

    autre = Livre("Le Petit Prince", "Antoine de Saint-Exupéry", 1943, 8.50)
    print("Par prix :", [l.titre for l in sorted([livre, autre])])

    try:
        livre.prix = 5
    except FrozenInstanceError:
        print("Modification refusée : le livre est immuable.")

    # Comparaison avec namedtuple
    t = LivreTuple("1984", "George Orwell", 1949, 9.90)
    print("namedtuple :", t[0], "| égal à un tuple :",
          t == ("1984", "George Orwell", 1949, 9.90))
