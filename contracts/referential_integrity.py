import pandas as pd
from pathlib import Path

ROOT_PATH = Path(__file__).resolve().parents[1]


def read_df(fileName: str) -> pd.DataFrame:
    
    FILE_PATH = (
        ROOT_PATH
        /
        "data"
        /
        "raw"
        /
        fileName
    )

    file_df = pd.read_csv(FILE_PATH) 

    return file_df


def validate_referential_integrity(df1: pd.DataFrame, df2: pd.DataFrame, column: str, relationship: str) -> dict:

    invalid_rows = df1[~df1[column].isin(df2[column])]
    total_rows = len(df1)
    invalid_count = len(invalid_rows)
    invalid_percentage = (invalid_count / total_rows) * 100 if total_rows > 0 else 0.0
    
    if not invalid_rows.empty:
        return {
            "status": "FAILED",
            "relationship": relationship,
            "invalid_records": invalid_rows,
            "invalid_count": invalid_count,
            "invalid_percentage": invalid_percentage
        }

    return {
                "status": "PASSED",
                "relationship": relationship
            }

def validate_ri_orders_to_customers() -> dict:

    customers_df = read_df("olist_customers_dataset.csv")
    orders_df = read_df("olist_orders_dataset.csv")

    output = validate_referential_integrity(orders_df, customers_df, "customer_id", "orders -> customers")

    return output

if __name__ == "__main__": 
    print(validate_ri_orders_to_customers())
