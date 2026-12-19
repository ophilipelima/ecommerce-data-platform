import pandera.pandas as pa

PRODUCTS_CONTRACT = pa.DataFrameSchema(

    columns={
        "product_id": pa.Column(
            str,
            nullable=False
        ),

        "product_category_name": pa.Column(
            str,
            nullable=False
        ),

        "product_name_lenght": pa.Column(
            int,
            nullable=False
        ),

        "product_description_lenght": pa.Column(
            int, 
            nullable=False
        ),

        "product_photos_qty": pa.Column(
            int,
            nullable=False
        ),

        "product_weight_g": pa.Column(
            int,
            nullable=False
        ),

        "product_length_cm": pa.Column(
            int,
            nullable=False
        ),

        "product_height_cm": pa.Column(
            int,
            nullable=False
        ),

        "product_width_cm": pa.Column(
            int,
            nullable=False
        )
    },

    unique="product_id",
    coerce=False,
    strict=True
)

def valid_contract(df):

    validated = PRODUCTS_CONTRACT.validate(
        df,
        lazy=True
    )
    return validated