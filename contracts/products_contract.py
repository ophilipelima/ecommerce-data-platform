import pandera.pandas as pa

PRODUCTS_CONTRACT = pa.DataFrameSchema(

    columns={
        "product_id": pa.Column(
            str,
            nullable=False
        ),

        "product_category_name": pa.Column(
            str,
            nullable=True
        ),

        "product_name_lenght": pa.Column(
            "Int64",
            nullable=True
        ),

        "product_description_lenght": pa.Column(
            "Int64", 
            nullable=True
        ),

        "product_photos_qty": pa.Column(
            "Int64",
            nullable=True
        ),

        "product_weight_g": pa.Column(
            "Int64",
            nullable=True
        ),

        "product_length_cm": pa.Column(
            "Int64",
            nullable=True
        ),

        "product_height_cm": pa.Column(
            "Int64",
            nullable=True
        ),

        "product_width_cm": pa.Column(
            "Int64",
            nullable=True
        )
    },

    unique="product_id",
    coerce=True,
    strict=True
)

def valid_df(df):

    validated = PRODUCTS_CONTRACT.validate(
        df,
        lazy=True
    )
    return validated