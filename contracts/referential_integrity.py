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
        df1: DataFrame que contém a chave extrangeira(FK)
        df2: Tabela referência que contém as chaves válidas
        column: coluna que relaciona as duas tabelas
        relationship: descrição do relacionamento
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
    status = "FAILED" if invalid_count > 0 else "PASSED"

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

    return validate_referential_integrity(
        df1=orders_df, 
        df2=customers_df, 
        column="customer_id",
        relationship="orders -> customers"
        )

def validate_ri_items_to_sellers() -> dict:

    orders_df = read_df("olist_order_items_dataset.csv")
    sellers_df = read_df("olist_sellers_dataset.csv")

    return validate_referential_integrity(
        df1=orders_df,
        df2=sellers_df,
        column="seller_id",
        relationship="order_items -> seller"
    )

def validate_ri_items_to_order() -> dict:

    orders_df = read_df("olist_orders_dataset.csv")
    order_items_df= read_df("olist_order_items_dataset.csv")

    return validate_referential_integrity(
        df1=order_items_df,
        df2=orders_df,
        column="order_id",
        relationship="order_items -> orders",
    )

def validate_ri_payments_to_orders() -> dict:

    orders_df = read_df("olist_orders_dataset.csv")
    payments_df = read_df("olist_order_payments_dataset.csv")

    return validate_referential_integrity(
        df1=payments_df,
        df2=orders_df,
        column="order_id",
        relationship="payments -> orders"
    )

def validate_ri_reviews_to_orders() -> dict: 

    orders_df = read_df("olist_orders_dataset.csv")
    reviews_df = read_df("olist_order_reviews_dataset.csv")

    return validate_referential_integrity(
        df1=reviews_df,
        df2=orders_df,
        column="order_id",
        relationship="reviews -> orders"
    )

def validate_ri_items_to_products() -> dict:

    order_items_df = read_df("olist_order_items_dataset.csv")
    products_df = read_df("olist_products_dataset.csv")

    return validate_referential_integrity(
        df1=order_items_df,
        df2=products_df,
        column="product_id",
        relationship="order_items -> product"
    )


if __name__ == "__main__": 
    print(validate_ri_payments_to_orders())