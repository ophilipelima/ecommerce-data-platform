import pandera.pandas as pa

ORDERS_SCHEMA = pa.DataFrameSchema(

    columns={

        "order_id": pa.Column(
            str,
            nullable=False
        ), 

        "customer_id": pa.Column(
            str,
            nullable=False
        ),

        "order_status": pa.Column(
            str,
            pa.Check.isin([
                "created",
                "approved",
                "invoiced",
                "processing",
                "shipped",
                "delivered",
                "unavailable",
                "canceled"
            ]),
            nullable=False
        ),

        "order_purchase_timestamp": pa.Column(
            pa.DateTime,
            nullable=False
        ),

        "order_approved_at": pa.Column(
            pa.DateTime,
            nullable=True
        ),

        "order_delivered_carrier_date": pa.Column(
            pa.DateTime,
            nullable=True
        ),

        "order_delivered_customer_date": pa.Column(
            pa.DateTime,
            nullable=True
        ),

        "order_estimated_delivery_date": pa.Column(
            pa.DateTime,
            nullable=True
        )
    },

    unique=["order_id"],

    strict=True,

    coerce=False
)

def validate_orders(df):

    validated_df = ORDERS_SCHEMA.validate(
        df,
        lazy=True
    )

    return validated_df