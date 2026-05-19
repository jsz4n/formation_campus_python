import pandas as pd
import requests


def enrich_client_email(email: str, api_key: str) -> str:
    """Fetch company size from external enrichment API for a single email.

    Args:
        email: Client email address.
        api_key: Authorization token for the enrichment API.

    Returns:
        The company size string, or 'unknown' if request fails.
    """
    try:
        resp = requests.get(
            f"https://api.enrichment.io/company?email={email}",
            headers={"Authorization": f"Bearer {api_key}"},
            timeout=5,
        )
        if resp.status_code == 200:
            data = resp.json()
            return data.get("size", "unknown")
    except Exception as e:
        print(f"  Erreur enrichissement {email}: {e}")

    return "unknown"


def enrich_clients(df: pd.DataFrame, api_key: str) -> pd.DataFrame:
    """Enrich the client DataFrame with company size.

    Args:
        df: Cleaned client DataFrame.
        api_key: Enrichment API key.

    Returns:
        New DataFrame containing a 'company_size' column.
    """
    enriched = []
    for _, row in df.iterrows():
        size = enrich_client_email(row["email"], api_key)
        enriched.append({**row.to_dict(), "company_size": size})

    return pd.DataFrame(enriched)
