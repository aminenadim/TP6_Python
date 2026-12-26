import json
from dataclasses import asdict, dataclass


@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self):
        for nom in ("titre", "realisateur"):
            valeur = getattr(self, nom)
            if not isinstance(valeur, str):
                raise TypeError(f"{nom} doit être une chaîne.")
            if not valeur.strip():
                raise ValueError(f"{nom} ne peut pas être vide.")
        # bool hérite de int : il faut l'exclure explicitement
        if type(self.annee) is not int:
            raise TypeError("annee doit être un entier.")
        if self.annee < 1888:  # date des premiers films
            raise ValueError("annee doit être au moins 1888.")
        if type(self.note) not in (int, float):
            raise TypeError("note doit être un nombre.")
        if not 0 <= self.note <= 10:  # rejette aussi NaN
            raise ValueError("note doit être entre 0 et 10.")
        object.__setattr__(self, "note", float(self.note))

    def __lt__(self, autre):
        if not isinstance(autre, Film):
            return NotImplemented
        return self.note < autre.note

    def est_classique(self):
        return self.annee < 2000

    def to_json(self):
        return json.dumps(asdict(self), ensure_ascii=False)

    @classmethod
    def from_json(cls, chaine):
        donnees = json.loads(chaine)
        if not isinstance(donnees, dict):
            raise ValueError("Un objet JSON est attendu.")
        return cls(**donnees)


class ListeFavoris:
    def __init__(self, films=()):
        self._films = []
        for film in films:
            self.ajouter(film)

    def ajouter(self, film):
        if not isinstance(film, Film):
            raise TypeError("Seuls des objets Film sont acceptés.")
        if film not in self._films:  # pas de doublons
            self._films.append(film)

    @property
    def films(self):
        return tuple(self._films)

    def to_json(self):
        return json.dumps([asdict(f) for f in self._films],
                          ensure_ascii=False)

    @classmethod
    def from_json(cls, chaine):
        donnees = json.loads(chaine)
        if not isinstance(donnees, list):
            raise ValueError("Une liste JSON est attendue.")
        return cls(Film(**d) for d in donnees)


if __name__ == "__main__":
    favoris = ListeFavoris([
        Film("Inception", "Christopher Nolan", 2010, 8.8),
        Film("Le Parrain", "Francis Ford Coppola", 1972, 9.2),
    ])
    for film in sorted(favoris.films):
        print(film.titre, film.note, "classique" if film.est_classique() else "")
    print(favoris.to_json())
