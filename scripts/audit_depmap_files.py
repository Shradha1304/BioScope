
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# 1. Configuration
# --------------------------------------------------

DATA_DIR = Path("data/raw/depmap/26Q3")

FILES = {
    "gene_effect": "CRISPRGeneEffect.csv",
    "model_metadata": "Model.csv",
    "gene_expression": (
        "OmicsExpressionTPMLogp1HumanProteinCodingGenes.csv"
    ),
}


# --------------------------------------------------
# 2. Inspect each dataset
# --------------------------------------------------

def inspect_dataset(dataset_name: str, filename: str):

    file_path = DATA_DIR / filename

    print("\n" + "=" * 70)
    print(f"DATASET: {dataset_name}")
    print("=" * 70)

    if not file_path.exists():
        print(f"ERROR: File not found: {file_path}")
        return

    print(f"File size: {file_path.stat().st_size / (1024**2):.2f} MB")

    # Read column names without loading the full dataset
    columns = pd.read_csv(file_path, nrows=0).columns.tolist()

    print(f"\nNumber of columns: {len(columns)}")
    print("\nFirst 15 columns:")
    print(columns[:15])

    # Read a small sample
    sample = pd.read_csv(file_path, nrows=5)

    print("\nFirst 5 rows:")
    print(sample.to_string(index=False))

    print("\nData types:")
    print(sample.dtypes.head(15))

    print("\nSample missing values:")
    print(sample.isnull().sum().head(15))


# --------------------------------------------------
# 3. Run audit
# --------------------------------------------------

def main():

    print("BIOSCOPE AI: DEPMAP DATA AUDIT")
    print(f"Data directory: {DATA_DIR.resolve()}")

    for dataset_name, filename in FILES.items():
        inspect_dataset(dataset_name, filename)

    print("\nInitial file inspection completed.")


if __name__ == "__main__":
    main()
