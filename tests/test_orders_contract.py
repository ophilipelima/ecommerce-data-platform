
import pandas as pd
import pytest
import pandera.pandas as pa

from contracts.orders_contract import (
    ORDERS_SCHEMA
)


@pytest.fixture
def valid_orders_df():

    df = pd.DataFrame({
        "order_id": ["order_1", "order_2"],
        "customer_id": ["customer_1", "customer_2"],
        "order_status": ["delivered", "canceled"],
        "order_purchase_timestamp": pd.to_datetime([
            "2017-01-01",
            "2017-01-02"
        ]),
        "order_approved_at": pd.to_datetime([
            "2017-01-01",
            None
        ]),
        "order_delivered_carrier_date": pd.to_datetime([
            "2017-01-02",
            None
        ]),
        "order_delivered_customer_date": pd.to_datetime([
            "2017-01-03",
            None
        ]),
        "order_estimated_delivery_date": pd.to_datetime([
            "2017-01-10",
            "2017-01-11"
        ])
    })

    return df


def test_valid_orders(valid_orders_df):

    validated = ORDERS_SCHEMA.validate(
        valid_orders_df
    )

    assert len(validated) == 2


def test_missing_customer_id(valid_orders_df):

    df = valid_orders_df.drop(
        columns=["customer_id"]
    )

    with pytest.raises(pa.errors.SchemaError):
        ORDERS_SCHEMA.validate(df)


def test_invalid_order_status(valid_orders_df):

    df = valid_orders_df.copy()

    df.loc[0, "order_status"] = "finished"

    with pytest.raises(pa.errors.SchemaError):
        ORDERS_SCHEMA.validate(df)


def test_duplicate_order_id(valid_orders_df):

    df = pd.concat(
        [valid_orders_df, valid_orders_df.iloc[[0]]],
        ignore_index=True
    )

    with pytest.raises(pa.errors.SchemaError):
        ORDERS_SCHEMA.validate(df)
