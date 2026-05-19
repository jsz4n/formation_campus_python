import pandas as pd


def clean_clients(df: pd.DataFrame) -> pd.DataFrame:
    """Clean client records and assign segmentation.

    This function:
    - Removes rows missing 'email' or 'revenue'
    - Normalizes emails to lowercase and strips whitespace
    - Converts revenue to numeric values, removing <= 0 or invalid entries
    - Creates a 'segment' column based on revenue thresholds:
        - revenue > 10000 => 'premium'
        - revenue > 1000 => 'standard'
        - otherwise => 'basic'

    Args:
        df: Input raw clients DataFrame.

    Returns:
        Cleaned and segmented DataFrame.
    """
    # Work on a copy to avoid SettingWithCopyWarning
    df_clean = df.dropna(subset=["email", "revenue"]).copy()

    df_clean["email"] = df_clean["email"].str.strip().str.lower()
    df_clean["revenue"] = pd.to_numeric(df_clean["revenue"], errors="coerce")

    # Keep only records with positive revenue
    df_clean = df_clean[df_clean["revenue"] > 0].copy()

    # Apply client segmentation
    df_clean["segment"] = df_clean["revenue"].apply(
        lambda x: "premium" if x > 10000 else ("standard" if x > 1000 else "basic")
    )

    return df_clean
