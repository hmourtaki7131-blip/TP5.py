
import csv


class CsvException(Exception):
    def __init__(self, message):
        super().__init__(message)


class FichierIntrouvableException(CsvException):
    pass


class LigneInvalideException(CsvException):
    pass


class PrixNegatifException(CsvException):
    pass


def charger_csv(chemin):
    articles = []

    try:
        with open(chemin, "r", encoding="utf-8") as fichier:
            lecteur = csv.reader(fichier, delimiter=";")

            for numero, ligne in enumerate(lecteur, start=1):

                # Ignorer les lignes vides
                if not ligne or all(col.strip() == "" for col in ligne):
                    continue

                # Vérifier le nombre de colonnes
                if len(ligne) != 3:
                    raise LigneInvalideException(
                        f"Ligne {numero} : 3 colonnes attendues."
                    )

                identifiant, nom, prix = ligne

                if not identifiant.strip() or not nom.strip():
                    raise LigneInvalideException(
                        f"Ligne {numero} : ID ou nom manquant."
                    )

                # Vérifier le prix numérique
                try:
                    prix = float(prix)
                except ValueError:
                    raise LigneInvalideException(
                        f"Ligne {numero} : prix non numérique."
                    )

                # Vérifier que le prix est positif
                if prix <= 0:
                    raise PrixNegatifException(
                        f"Ligne {numero} : prix doit être positif."
                    )

                articles.append({
                    "id": identifiant.strip(),
                    "nom": nom.strip(),
                    "prix": prix
                })

    except FileNotFoundError:
        raise FichierIntrouvableException(
            "Le fichier CSV est introuvable."
        )

    return articles
