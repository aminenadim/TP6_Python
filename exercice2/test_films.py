import unittest
from dataclasses import FrozenInstanceError

from films import Film, ListeFavoris


def film(**champs):
    base = {"titre": "Test", "realisateur": "Real", "annee": 2000, "note": 5}
    return Film(**(base | champs))


class TestFilm(unittest.TestCase):
    def test_immuable(self):
        with self.assertRaises(FrozenInstanceError):
            film().note = 1

    def test_classique(self):
        self.assertTrue(film(annee=1999).est_classique())
        self.assertFalse(film(annee=2000).est_classique())

    def test_bornes_note(self):
        self.assertEqual(film(note=0).note, 0.0)
        self.assertEqual(film(note=10).note, 10.0)
        for note in (-0.1, 10.1, float("nan"), float("inf")):
            with self.subTest(note=note), self.assertRaises(ValueError):
                film(note=note)

    def test_valeurs_nulles_et_types(self):
        for champs in ({"titre": None}, {"realisateur": 3}, {"annee": None},
                       {"annee": "1999"}, {"note": None}, {"note": True}):
            with self.subTest(champs=champs), self.assertRaises(TypeError):
                film(**champs)

    def test_valeurs_invalides(self):
        for champs in ({"titre": "  "}, {"realisateur": ""}, {"annee": 0}):
            with self.subTest(champs=champs), self.assertRaises(ValueError):
                film(**champs)

    def test_tri_par_note(self):
        a, b = film(titre="A", note=9), film(titre="B", note=3)
        self.assertEqual(sorted([a, b]), [b, a])

    def test_json(self):
        original = film(titre="Amélie")
        self.assertEqual(Film.from_json(original.to_json()), original)
        with self.assertRaises(ValueError):
            Film.from_json("pas du json")
        with self.assertRaises(TypeError):
            Film.from_json('{"titre": "A"}')

    def test_favoris(self):
        favoris = ListeFavoris([film(), film()])
        self.assertEqual(len(favoris.films), 1)
        copie = ListeFavoris.from_json(favoris.to_json())
        self.assertEqual(copie.films, favoris.films)
        self.assertEqual(ListeFavoris().to_json(), "[]")
        with self.assertRaises(TypeError):
            favoris.ajouter(None)


if __name__ == "__main__":
    unittest.main()
