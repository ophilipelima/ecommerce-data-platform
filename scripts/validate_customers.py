import pandas as pd
from pathlib import Path
import pandera.pandas as pa

from contracts.customers_contract import validate_customers 

ROOT_PATH = Path(__file__).resolve().parents[1]

FILE_PATH = (
    ROOT_PATH
    / "data"
    / "raw"
    / "olist_customers_dataset.csv"
)

def main():

    # 1. Leitura da fonte
    df = pd.read_csv(
        FILE_PATH,
        dtype={
            "customer_id": str,
            "customer_unique_id": str
        }
    )

    # 2. Validação do contrato
    try:

        validated_df = validate_customers(df)

        print("Data Contract aprovado!")
        print(f"Registros validados: {len(validated_df)}")

    except pa.errors.SchemaErrors as error:

        print("Falha na validação do Data Contract!")

        print("\nDetalhamento dos erros:")
        print(error.failure_cases)


if __name__ == "__main__":
    main()

