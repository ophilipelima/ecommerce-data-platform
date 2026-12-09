import pandas as pd
import pytest
import pandera.pandas as pa

from contracts.customers_contract import (
    CUSTOMERS_SCHEMA
)

@pytest.fixture
def valid_customers_df():
    df = pd.DataFrame({
        "customer_id": ["customer1", "customer2"],
        "customer_unique_id": ["customer_unique1", "customer_unique2"],
        "customer_zip_code_prefix": [12345, 54321],
        "customer_city": ["Rio de Janeiro", "Distrito Federal"],
        "customer_state": ["RJ", "DF"]
    })

    return df

def test_coluns_number(valid_customers_df):

    validated = CUSTOMERS_SCHEMA.validate(
        valid_customers_df
    )
    assert len(validated.columns) == 5

def test_duplicated_customer(valid_customers_df):

    df = pd.concat(
        [valid_customers_df, valid_customers_df.iloc[[0]]], 
        ignore_index=True
        )

    with pytest.raises(pa.errors.SchemaError):
        CUSTOMERS_SCHEMA.validate(df)