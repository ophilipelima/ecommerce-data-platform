import pandas as pd
from pathlib import Path

ROOT_PATH = Path(__file__).resolve().parents[1]


def read_df(file_name: str) -> pd.DataFrame:
    
    FILE_PATH = (
        ROOT_PATH
        /
        "data"
        /
        "raw"
        /
        file_name
    )

    file_df = pd.read_csv(FILE_PATH) 

    return file_df


def validate_referential_integrity(df1: pd.DataFrame, df2: pd.DataFrame, column: str, relationship: str) -> dict:
    """
        df1: tabela que contém a chave extrangeira(FK)
    """

    if column not in df1.columns:
        raise KeyError(f"A coluna '{column}' não encontrada em df1")
    
    if column not in df2.columns:
        raise KeyError(f"A coluna '{column}' não encontrada em df2")

    # ignorar nulos
    valid_keys_df2 = df2[column].dropna()

    invalid_mask = ~df1[column].isin(valid_keys_df2)
    invalid_rows = df1[invalid_mask]

    total_rows = len(df1)
    invalid_count = len(invalid_rows)
    invalid_percentage = (invalid_count / total_rows) * 100 if total_rows > 0 else 0.0
    status = "FAILED" if invalid_count > 1 else "PASSED"

    return {
            "status": status,
            "relationship": relationship,
            "invalid_records": invalid_rows,
            "invalid_count": invalid_count,
            "invalid_percentage": invalid_percentage
        }

def validate_ri_orders_to_customers() -> dict:

    customers_df = read_df("olist_customers_dataset.csv")
    orders_df = read_df("olist_orders_dataset.csv")

    output = validate_referential_integrity(orders_df, customers_df, "customer_id", "orders -> customers")

    return output

def validate_ri_items_to_order() -> dict:

    orders_df = read_df("olist_orders_dataset.csv")
    order_items_df= read_df("olist_order_items_dataset.csv")

    return validate_referential_integrity(
        df1=order_items_df,
        df2=orders_df,
        column="order_id",
        relationship="order_items -> orders",
    )

if __name__ == "__main__": 
    print(validate_ri_items_to_order())