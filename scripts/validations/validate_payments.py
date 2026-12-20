import pandas as pd
from pathlib import Path
import pandera.pandas as pa

from contracts.payments_contract import valid_schema

ROOT_PATH = Path(__file__).resolve().parents[2]

FILE_PATH = (
    ROOT_PATH
    / "data"
    / "raw"
    / "olist_order_payments_dataset.csv"
)

def main():

    # 1. Leitura da fonte
    df = pd.read_csv(
        FILE_PATH,
        dtype={
            "order_id": str
        }
    )

    # 2. Validação do contrato
    try:

        validated_df = valid_schema(df)

        print("Data Contract aprovado!")
        print(f"Registros validados: {len(validated_df)}")

    except pa.errors.SchemaErrors as error:

        print("Falha na validação do Data Contract!")

        print("\nDetalhamento dos erros:")
        print(error.failure_cases)


if __name__ == "__main__":
    main()

