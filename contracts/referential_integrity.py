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


def validate_referential_integrity(tableName1: str, tableName2: str, column: str) -> dict:

    df1 = read_df(tableName1)
    df2 = read_df(tableName2)

    invalid_rows = df1[~df1[column].isin(df2[column])]
    total_rows = len(df1)
    invalid_count = len(invalid_rows)
    invalid_percentage = (invalid_count / total_rows) * 100 if total_rows > 0 else 0.0
    
    if not invalid_rows.empty:
        return {
            "status": "FAILED",
            "relatioship": f"{tableName1} -> {tableName2}",
            "invalid_records": invalid_rows,
            "invalid_count": invalid_count,
            "invalid_percentage": invalid_percentage
        }

    return {
                "status": "PASSED",
            }

if __name__ == "__main__": 

    data = validate_referential_integrity("olist_orders_dataset.csv", "olist_customers_dataset.csv", "customer_id")   

    print(data)
        
