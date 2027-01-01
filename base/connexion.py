import sqlite3

NOM_BASE = "depenses.db"


def ouvrir_connexion():
    """Ouvre la base de données et renvoie la connexion."""
    return sqlite3.connect(NOM_BASE)


def creer_tables():
    """Crée les tables si elles n'existent pas encore."""
    connexion = ouvrir_connexion()
    connexion.execute("""
        CREATE TABLE IF NOT EXISTS operations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL CHECK (type IN ('revenu', 'depense')),
            montant INTEGER NOT NULL CHECK (montant > 0)
        )
    """)
    connexion.commit()
    connexion.close()


if __name__ == "__main__":
    creer_tables()
    print("La base est prête.")