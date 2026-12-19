import pandera.pandas as pa

SELLERS_CONTRACT = pa.DataFrameSchema(
    columns={
        "seller_id": pa.Column(
            str,
            nullable=False
        ),

        "seller_zip_code_prefix": pa.Column(
            int,
            nullable=False
        ),

        "seller_city": pa.Column(
            str,
            nullable=False
        ),

        "seller_state": pa.Column(
            str, 
            nullable=False
        )
    },

    unique="seller_id",
    coerce=False,
    strict=True
)

def valid_contract(df):

    validated = SELLERS_CONTRACT.validate(
        df,
        lazy=True
    )
    return validated