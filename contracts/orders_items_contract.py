import pandera.pandas as pa

ORDERS_ITEMS_SCHEMA = pa.DataFrameSchema(

    columns={

        "order_id": pa.Column(
            str,
            nullable=False
        ),

        "order_item_id": pa.Column(
            int,
            nullable=False
        ),

        "product_id": pa.Column(
            str,
            nullable=False
        ),

        "seller_id": pa.Column(
            str,
            nullable=False
        ),

        "shipping_limit_date": pa.Column(
            pa.DateTime, 
            nullable=False
        ),

        "price": pa.Column(
            float,
            nullable=False, 
            checks=pa.Check.ge(0)
        ),

        "freight_value": pa.Column(
            float,
            nullable=False,
            checks=pa.Check.ge(0)
        )
    },

    #chave composta
    unique=["order_id","order_item_id"],

    strict=True,
    
    coerce=False
)

def validate_items(df):
    
    validated = ORDERS_ITEMS_SCHEMA.validate(
        df,
        lazy=True
    )
    return validated

