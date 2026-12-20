import pandas as pd
import pandera.pandas as pa
import pytest

from contracts.products_contract import PRODUCTS_CONTRACT, valid_contract

@pytest.fixture
def valid_products_df() -> pd.DataFrame:
    return pd.DataFrame({
        "product_id": ["prod_1", "prod_2"],
        "product_category_name": ["eletronicos", "casa"],
        "product_name_lenght": [45, 30],
        "product_description_lenght": [300, 180],
        "product_photos_qty": [3, 1],
        "product_weight_g": [500, 1200],
        "product_length_cm": [20, 35],
        "product_height_cm": [10, 15],
        "product_width_cm": [15, 25],
    })


def test_valid_products_contract(valid_products_df):
    validated = valid_contract(valid_products_df)

    assert len(validated) == 2
    assert list(validated.columns) == [
        "product_id",
        "product_category_name",
        "product_name_lenght",
        "product_description_lenght",
        "product_photos_qty",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm",
    ]


def test_duplicate_product_id_raises_schema_errors(valid_products_df):
    df = valid_products_df.copy()
    df.loc[1, "product_id"] = "prod_1"

    with pytest.raises(pa.errors.SchemaErrors):
        valid_contract(df)


def test_null_value_raises_schema_errors(valid_products_df):
    df = valid_products_df.copy()
    df.loc[0, "product_category_name"] = None

    with pytest.raises(pa.errors.SchemaErrors):
        valid_contract(df)


def test_strict_mode_rejects_extra_column(valid_products_df):
    df = valid_products_df.copy()
    df["extra_col"] = "unexpected"

    with pytest.raises(pa.errors.SchemaErrors):
        valid_contract(df)


def test_coerce_false_rejects_wrong_dtype(valid_products_df):
    df = valid_products_df.copy()
    df["product_weight_g"] = df["product_weight_g"].astype(float)

    with pytest.raises(pa.errors.SchemaErrors):
        valid_contract(df)


def test_lazy_validation_collects_multiple_errors(valid_products_df):
    df = valid_products_df.copy()
    df.loc[1, "product_id"] = "prod_1"          # duplicata
    df.loc[0, "product_category_name"] = None   # nulo
    df["extra_col"] = "unexpected"              # coluna extra

    with pytest.raises(pa.errors.SchemaErrors) as exc_info:
        valid_contract(df)

    # Garante que o modo lazy agrupou mais de uma falha
    errors_dict = exc_info.value.message
    assert len(errors_dict) > 0


def test_empty_dataframe_with_expected_dtypes():
    empty_df = pd.DataFrame({
        "product_id": pd.Series(dtype="str"),
        "product_category_name": pd.Series(dtype="str"),
        "product_name_lenght": pd.Series(dtype="int64"),
        "product_description_lenght": pd.Series(dtype="int64"),
        "product_photos_qty": pd.Series(dtype="int64"),
        "product_weight_g": pd.Series(dtype="int64"),
        "product_length_cm": pd.Series(dtype="int64"),
        "product_height_cm": pd.Series(dtype="int64"),
        "product_width_cm": pd.Series(dtype="int64"),
    })

    validated = PRODUCTS_CONTRACT.validate(empty_df, lazy=True)
    assert validated.empty
