from campus_python.cleaning import clean_clients
from campus_python.config import Config
from campus_python.database import load_clients
from campus_python.enrichment import enrich_clients
from campus_python.metrics import calculate_metrics, generate_report
from campus_python.notifier import send_report_email


def run():
    """Execute the client data processing pipeline."""
    print("Démarrage du traitement...")

    # --- Loading data ---
    print("Chargement des données clients...")
    try:
        df = load_clients(Config.DB_PATH)
        print(f"  {len(df)} clients chargés")
    except Exception as e:
        print(f"  Erreur chargement base de données : {e}")
        return

    # --- Cleaning ---
    print("Nettoyage des données...")
    df_clean = clean_clients(df)
    print(f"  {len(df_clean)} clients après nettoyage")

    # --- Enrichment via external API ---
    print("Enrichissement via API...")
    df_enriched = enrich_clients(df_clean, Config.API_KEY)

    # --- Metric calculations ---
    print("Calcul des métriques...")
    metrics = calculate_metrics(df_enriched)
    print(f"  Revenue total : {metrics['total_revenue']:,.0f} €")
    print(f"  Revenue moyen : {metrics['avg_revenue']:,.0f} €")
    print(f"  Clients premium : {metrics['premium_count']}")
    print(f"  Clients à risque churn : {metrics['churn_risk_count']}")

    # --- Generating report ---
    print("Génération du rapport...")
    report = generate_report(df_enriched, metrics)

    # Write report to local text file
    try:
        with open("rapport.txt", "w", encoding="utf-8") as f:
            f.write(report)
        print("  Rapport écrit dans rapport.txt")
    except Exception as e:
        print(f"  Erreur écriture du rapport : {e}")

    # --- Sending email ---
    send_report_email(report, Config)

    print("Traitement terminé.")


if __name__ == "__main__":
    run()
