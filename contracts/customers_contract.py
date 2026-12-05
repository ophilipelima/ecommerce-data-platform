import pandera.pandas as pa

ORDER_SCHEMA = pa.DataFrameSchema(

    columns={

        "custumer_id": pa.Column(
            str,
            nullable=False
        ),

        "customer_unique_id": pa.Column(
            str,
            nullable=False
        ),

        "customer_zip_code_prefix": pa.Column(
            int,
            nullable=True
        ),

        "customer_city": pa.Column(
            str,
            nullable=True
        ),

        "customer_state": pa.Column(
            str,
            nullable=True
        )
    },

    unique=["order_id"],
    strict=True,
    coerce=False

)

def validate_customers(df):
    validated_df = ORDER_SCHEMA.validate(
        df,
        lazy=True
    )