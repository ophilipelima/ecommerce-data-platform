import pytest
import pandas as pd
from pandas.testing import assert_frame_equal
from contracts.referential_integrity import (
    validate_referential_integrity
    )

@pytest.fixture
def orders_and_customers_df():
    orders_df = pd.DataFrame({
        "order_id": ["order1", "order2", "order3", "order4"],
        "customer_id": ["customer1", "customer2", "customer3", "customer4"]
    }
    )

    customers_df = pd.DataFrame({
        "customer_id": ["customer1", "customer2", "customer3", "customer4"]
    })

    return orders_df, customers_df

def test_referetial_integrity_passed(orders_and_customers_df):

    orders_df, customers_df = orders_and_customers_df

    result = validate_referential_integrity(orders_df, customers_df, column="customer_id", relationship="orders -> customers")

    assert result["status"] == "PASSED"

def test_referential_integrity_fail(orders_and_customers_df):
    
    orders_df, customers_df = orders_and_customers_df
    customers_fail_df = customers_df.drop([0, 1])

    result = validate_referential_integrity(orders_df, customers_fail_df, column="customer_id", relationship="orders -> customers")

    expected_invalid = pd.DataFrame({
        "order_id": ["order1", "order2"],
        "customer_id": ["customer1", "customer2"],
        })
     
    assert result["status"] == "FAILED"
    assert result["relationship"] == "orders -> customers"
    assert result["invalid_count"] == 2
    assert result["invalid_percentage"] == 50.0
    assert_frame_equal(result["invalid_records"], expected_invalid)

def test_referential_integrity_null_fk_fails(orders_and_customers_df):

    orders_df, customers_df = orders_and_customers_df

    orders_with_null_df = orders_df.copy()

    orders_with_null_df.loc[[0, 1], "customer_id"] = pd.NA

    result = validate_referential_integrity(
        orders_with_null_df,
        customers_df,
        column="customer_id",
        relationship="orders -> customers",
    )

    expected_invalid = pd.DataFrame({
        "order_id": ["order1", "order2"],
        "customer_id": [None, None],
    })

    assert result["status"] == "FAILED"
    assert result["invalid_count"] == 2
    assert result["invalid_percentage"] == 50.0
    assert_frame_equal(result["invalid_records"], expected_invalid)


    

