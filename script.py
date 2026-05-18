"""
⚠️  VERSION "AVANT" — à ne PAS imiter.

Ce script fait tout dans un seul fichier de 150+ lignes.
Objectif de l'exercice : identifier les problèmes et proposer une restructuration.
"""

import pandas as pd
import requests
import sqlite3
import smtplib
import os

# ⚠️  Credentials en dur
DB_PATH = "clients.db"
API_KEY = "sk-prod-abc123xyz"
SMTP_PASSWORD = "motdepasse123"
REPORT_RECIPIENTS = ["ceo@startup.io", "ops@startup.io"]


def run():
    print("Démarrage du traitement...")

    # --- Chargement des données ---
    print("Chargement des données clients...")
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("SELECT * FROM clients", conn)
    conn.close()
    print(f"  {len(df)} clients chargés")

    # --- Nettoyage ---
    print("Nettoyage des données...")
    df = df.dropna(subset=["email", "revenue"])
    df["email"] = df["email"].str.strip().str.lower()
    df["revenue"] = pd.to_numeric(df["revenue"], errors="coerce")
    df = df[df["revenue"] > 0]
    df["segment"] = df["revenue"].apply(
        lambda x: "premium" if x > 10000 else ("standard" if x > 1000 else "basic")
    )
    print(f"  {len(df)} clients après nettoyage")

    # --- Enrichissement via API externe ---
    print("Enrichissement via API...")
    enriched = []
    for _, row in df.iterrows():
        try:
            resp = requests.get(
                f"https://api.enrichment.io/company?email={row['email']}",
                headers={"Authorization": f"Bearer {API_KEY}"},
                timeout=5,
            )
            if resp.status_code == 200:
                data = resp.json()
                enriched.append({**row.to_dict(), "company_size": data.get("size", "unknown")})
            else:
                enriched.append({**row.to_dict(), "company_size": "unknown"})
        except Exception as e:
            print(f"  Erreur enrichissement {row['email']}: {e}")
            enriched.append({**row.to_dict(), "company_size": "unknown"})
    df = pd.DataFrame(enriched)

    # --- Calcul des métriques ---
    print("Calcul des métriques...")
    total_revenue = df["revenue"].sum()
    avg_revenue = df["revenue"].mean()
    premium_count = len(df[df["segment"] == "premium"])
    churn_risk = df[df["revenue"] < df["revenue"].quantile(0.1)]

    print(f"  Revenue total : {total_revenue:,.0f} €")
    print(f"  Revenue moyen : {avg_revenue:,.0f} €")
    print(f"  Clients premium : {premium_count}")
    print(f"  Clients à risque churn : {len(churn_risk)}")

    # --- Génération du rapport ---
    print("Génération du rapport...")
    report_lines = [
        "=== RAPPORT MENSUEL ===",
        f"Revenue total : {total_revenue:,.0f} €",
        f"Revenue moyen : {avg_revenue:,.0f} €",
        f"Clients premium : {premium_count}",
        f"Clients à risque : {len(churn_risk)}",
        "",
        "Détail par segment :",
    ]
    for segment in ["premium", "standard", "basic"]:
        seg_df = df[df["segment"] == segment]
        report_lines.append(
            f"  {segment.upper()} : {len(seg_df)} clients, {seg_df['revenue'].sum():,.0f} € de revenue"
        )

    report = "\n".join(report_lines)

    with open("rapport.txt", "w") as f:
        f.write(report)

    # --- Envoi par email ---
    print("Envoi du rapport par email...")
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login("reports@startup.io", SMTP_PASSWORD)
        for recipient in REPORT_RECIPIENTS:
            server.sendmail("reports@startup.io", recipient, report)
        server.quit()
        print("  Rapport envoyé")
    except Exception as e:
        print(f"  Erreur envoi email : {e}")

    print("Traitement terminé.")


if __name__ == "__main__":
    run()
