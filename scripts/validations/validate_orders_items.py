import pandera.pandas as pa
import pandas as pd
from pathlib import Path

from contracts.orders_items_contract import validate_items

ROOT_PATH = Path(__file__).resolve().parents[2]


FILE_PATH = (ROOT_PATH
              / "data"
              / "raw"
              /"olist_order_items_dataset.csv"
)

def main():

    df = pd.read_csv(FILE_PATH, 
                dtype={
                    "order_id": str,
                    "seller_id": str,
                    "product_id": str
                })
    
    # Normalização de campos temporais

    coluna = "shipping_limit_date"

    df[coluna] = pd.to_datetime(df[coluna], errors="raise")

    try:

        validated_df = validate_items(df)

        print("Data Contract aprovado!")
        print(f"Registros validados: {len(validated_df)}")

    except pa.errors.SchemaErrors as error:

        print("Falha na verificação do Data Contract")
        print("\nDetalhamento de erros")
        print(error.failure_cases)

if __name__ == "__main__":
    main()


    

    