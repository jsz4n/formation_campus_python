import os
import sqlite3


def seed_database(db_path: str = "clients.db"):
    """Creates a SQLite database with test clients for the application.

    If the database file already exists, it is deleted and recreated.
    """
    if os.path.exists(db_path):
        os.remove(db_path)
        print(f"Base de données existante '{db_path}' supprimée.")

    print(f"Création de la base de données '{db_path}'...")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Create the clients table
    cursor.execute(
        """
        CREATE TABLE clients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            revenue TEXT
        )
    """
    )

    # Mock client data:
    # Includes standard clients, client with dirty email, client with non-numeric revenue,
    # client with null email, client with null revenue, client with negative revenue
    mock_clients = [
        ("Alice Dupont", " ALICE.DUPONT@GMAIL.COM ", "15000"),  # Premium
        ("Bob Smith", "bob.smith@company.com", "5000"),  # Standard
        ("Charlie Martin", "charlie@startup.io", "500"),  # Basic
        ("David Noir", "david.noir@example.com", "-100"),  # Invalid (negative revenue)
        ("Eva White", None, "2000"),  # Invalid (no email)
        ("Frank Miller", "frank.miller@example.com", None),  # Invalid (no revenue)
        ("Grace Hopper", "grace.hopper@science.org", "invalid_rev"),  # Invalid (string revenue)
        ("Henry Ford", "henry@ford.com", "12000"),  # Premium
        ("Ivy Green", "ivy.green@nature.org", "800"),  # Basic
        ("Jack Black", "jack.black@music.com", "1500"),  # Standard
    ]

    cursor.executemany(
        """
        INSERT INTO clients (name, email, revenue) VALUES (?, ?, ?)
    """,
        mock_clients,
    )

    conn.commit()
    conn.close()
    print("Base de données initialisée avec succès.")


if __name__ == "__main__":
    seed_database()
