import pytest
import pandera.pandas as pa
import pandas as pd

from contracts.orders_items_contract import (
    ORDERS_ITEMS_SCHEMA
)

@pytest.fixture
def valid_order_items_df():

    df = pd.DataFrame({
        "order_id": ["orderid1", "orderid2"],
        "order_item_id": [1, 2],
        "product_id": ["product1", "product2"],
        "seller_id": ["seller_1", "seller2"],
        "shipping_limit_date": pd.to_datetime(["2017-03-13", "2017-05-10"]),
        "price": [14.50, 5.50],
        "freight_value": [5.00, 7.00]
    })

    return df

def test_valid_orders_itens(valid_order_items_df):

    validated = ORDERS_ITEMS_SCHEMA.validate(
        valid_order_items_df
    )

    assert len(validated) == 2


def test_missing_order_id(valid_order_items_df):

    df = valid_order_items_df.drop(
        columns="order_id")

    with pytest.raises(pa.errors.SchemaError):
        ORDERS_ITEMS_SCHEMA.validate(df)


def test_negative_price(valid_order_items_df):

    df = valid_order_items_df.copy()
    df.loc[0, "price"] = -10.00

    with pytest.raises(pa.errors.SchemaError):
        ORDERS_ITEMS_SCHEMA.validate(df)

def test_null_product_id(valid_order_items_df):

    df = valid_order_items_df.copy()
    df.loc[1, "product_id"] = None

    with pytest.raises(pa.errors.SchemaError):
        ORDERS_ITEMS_SCHEMA.validate(df)

def test_duplicate_key(valid_order_items_df):

    df = pd.concat([valid_order_items_df, valid_order_items_df.iloc[[0]]], ignore_index=True)

    with pytest.raises(pa.errors.SchemaError):
        ORDERS_ITEMS_SCHEMA.validate(df)