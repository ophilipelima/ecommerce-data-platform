import pytest
import pandas as pd
from contracts.referential_integrity import validate_referential_integrity

@pytest.fixture
def orders_and_customers_df():
    orders_df = pd.DataFrame({
        "order_id": ["order1", "order2", "order3", "order4"],
        "customer_id": ["customer1", "customer2", "customer3", "customer4"]
    }
    )

    customers_df = pd.DataFrame({
        "curstomer_id": ["customer1", "customer2", "customer3", "customer4"]
    })

    return orders_df, customers_df

def test_referetial_integrity_passed(orders_and_customers_df):

    orders_df, customers_df = orders_and_customers_df

    assert len(orders_df) == 4
    assert len(customers_df) == 4
    

