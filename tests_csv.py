
import unittest
import tempfile
import os

from csv_reader import (
    charger_csv,
    FichierIntrouvableException,
    LigneInvalideException,
    PrixNegatifException
)


class TestCSV(unittest.TestCase):

    def creer_fichier(self, contenu):
        fichier = tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            delete=False
        )
        fichier.write(contenu)
        fichier.close()
        return fichier.name

    def test_csv_valide(self):
        chemin = self.creer_fichier(
            "1;Clavier;150\n2;Souris;80\n3;Ecran;1200\n"
        )
        try:
            articles = charger_csv(chemin)
            self.assertEqual(len(articles), 3)
            self.assertEqual(articles[0]["nom"], "Clavier")
        finally:
            os.remove(chemin)

    def test_fichier_absent(self):
        with self.assertRaises(FichierIntrouvableException):
            charger_csv("fichier_inexistant.csv")

    def test_prix_non_numerique(self):
        chemin = self.creer_fichier("1;Clavier;abc\n")
        try:
            with self.assertRaises(LigneInvalideException):
                charger_csv(chemin)
        finally:
            os.remove(chemin)

    def test_prix_negatif(self):
        chemin = self.creer_fichier("1;Clavier;-50\n")
        try:
            with self.assertRaises(PrixNegatifException):
                charger_csv(chemin)
        finally:
            os.remove(chemin)

    def test_colonne_manquante(self):
        chemin = self.creer_fichier("1;Clavier\n")
        try:
            with self.assertRaises(LigneInvalideException):
                charger_csv(chemin)
        finally:
            os.remove(chemin)


if __name__ == "__main__":
    unittest.main()
