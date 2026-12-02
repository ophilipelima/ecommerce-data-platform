import pandas as pd
from pathlib import Path
import pandera.pandas as pa

from contracts.orders_contract import validate_orders

ROOT_PATH = Path(__file__).resolve().parents[1]

FILE_PATH = (
    ROOT_PATH
    / "data"
    / "raw"
    / "olist_orders_dataset.csv"
)

def main():

    # 1. Leitura da fonte
    df = pd.read_csv(
        FILE_PATH,
        dtype={
            "order_id": str,
            "customer_id": str
        }
    )

    # 2. Normalização dos campos temporais
    date_columns = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    for column in date_columns:
        df[column] = pd.to_datetime(
            df[column],
            errors="raise"
        )

    # 3. Validação do contrato
    try:

        validated_df = validate_orders(df)

        print("Data Contract aprovado!")
        print(f"Registros validados: {len(validated_df)}")

    except pa.errors.SchemaErrors as error:

        print("Falha na validação do Data Contract!")

        print("\nDetalhamento dos erros:")
        print(error.failure_cases)


if __name__ == "__main__":
    main()

