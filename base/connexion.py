import sqlite3

NOM_BASE = "depenses.db"


def ouvrir_connexion():
    """Ouvre la base de données et renvoie la connexion."""
    connexion = sqlite3.connect(NOM_BASE)
    connexion.execute("PRAGMA foreign_keys = ON")
    return connexion


def creer_tables():
    """Crée les tables si elles n'existent pas encore."""
    connexion = ouvrir_connexion()
    with connexion:
        connexion.execute("""
            CREATE TABLE IF NOT EXISTS utilisateurs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL UNIQUE,
                mot_de_passe_hache TEXT NOT NULL,
                code_secours_hache TEXT NOT NULL
            )
        """)
        connexion.execute("""
            CREATE TABLE IF NOT EXISTS operations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                utilisateur_id INTEGER NOT NULL,
                type TEXT NOT NULL CHECK (type IN ('revenu', 'depense')),
                montant INTEGER NOT NULL CHECK (montant > 0),
                categorie TEXT NOT NULL,
                date_operation TEXT NOT NULL,
                description TEXT,
                moyen_paiement TEXT NOT NULL CHECK (
                    moyen_paiement IN ('especes', 'wave', 'orange_money', 'carte')
                ),
                FOREIGN KEY (utilisateur_id) REFERENCES utilisateurs (id)
            )
        """)
    connexion.close()


if __name__ == "__main__":
    creer_tables()
    print("La base est prête.")