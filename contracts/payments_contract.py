import pandera.pandas as pa
import pandas as pd

PAYMENTS_CONTRACT = pa.DataFrameSchema(
    columns= {
        "order_id": pa.Column(
            str, 
            nullable=False
        ),

        "payment_sequential": pa.Column(
            int,
            nullable=False
        ),

        "payment_type": pa.Column(
            str,
            checks=pa.Check.isin(
                "credit_card",
                "boleto",
                "voucher",
                "debit_card",
                "not_defined"
            ),
            nullable=False
        ),

        "payment_installments": pa.Column(
            int,
            nullable=False
        ),

        "payment_value": pa.Column(
            float,
            nullable=False
        )
    },

    coerce=False,
    strict=True,
    unique=["order_id", "payment_sequential"]
)

def valid_schema(df):

    validated = PAYMENTS_CONTRACT.validate(
        df
    )
    return validated