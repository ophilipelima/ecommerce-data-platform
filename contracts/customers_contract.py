import pandera.pandas as pa

CUSTOMERS_SCHEMA = pa.DataFrameSchema(

    columns={

        "customer_id": pa.Column(
            str,
            nullable=False,
            unique=True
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

def validate_df(df):
    validated_df = CUSTOMERS_SCHEMA.validate(
        df,
        lazy=True
    )
    return validated_df