import pandas as pd
import pandera.pandas as pa
import pytest

from contracts.sellers_contract import SELLERS_CONTRACT, valid_contract


@pytest.fixture
def valid_sellers_df() -> pd.DataFrame:
    return pd.DataFrame({
        "seller_id": ["seller_1", "seller_2"],
        "seller_zip_code_prefix": [13000, 20040],
        "seller_city": ["campinas", "rio de janeiro"],
        "seller_state": ["SP", "RJ"],
    })


def test_valid_sellers_contract(valid_sellers_df):
    validated = valid_contract(valid_sellers_df)

    assert len(validated) == 2
    assert list(validated.columns) == [
        "seller_id",
        "seller_zip_code_prefix",
        "seller_city",
        "seller_state",
    ]


def test_duplicate_seller_id_raises_schema_errors(valid_sellers_df):
    df = valid_sellers_df.copy()
    df.loc[1, "seller_id"] = "seller_1"

    with pytest.raises(pa.errors.SchemaErrors):
        valid_contract(df)


def test_null_value_raises_schema_errors(valid_sellers_df):
    df = valid_sellers_df.copy()
    df.loc[0, "seller_city"] = None

    with pytest.raises(pa.errors.SchemaErrors):
        valid_contract(df)


def test_strict_mode_rejects_extra_column(valid_sellers_df):
    df = valid_sellers_df.copy()
    df["extra_col"] = "unexpected"

    with pytest.raises(pa.errors.SchemaErrors):
        valid_contract(df)


def test_coerce_false_rejects_wrong_dtype(valid_sellers_df):
    df = valid_sellers_df.copy()
    # seller_zip_code_prefix deve ser int, não str
    df["seller_zip_code_prefix"] = df["seller_zip_code_prefix"].astype(str)

    with pytest.raises(pa.errors.SchemaErrors):
        valid_contract(df)


def test_missing_required_column_raises_schema_errors(valid_sellers_df):
    df = valid_sellers_df.drop(columns=["seller_state"])

    with pytest.raises(pa.errors.SchemaErrors):
        valid_contract(df)


def test_lazy_validation_collects_multiple_errors(valid_sellers_df):
    df = valid_sellers_df.copy()
    df.loc[1, "seller_id"] = "seller_1"   # duplicata
    df.loc[0, "seller_city"] = None         # nulo
    df["extra_col"] = "unexpected"          # coluna extra

    with pytest.raises(pa.errors.SchemaErrors) as exc_info:
        valid_contract(df)

    assert len(exc_info.value.message) > 0


def test_empty_dataframe_with_expected_dtypes():
    empty_df = pd.DataFrame({
        "seller_id": pd.Series(dtype="str"),
        "seller_zip_code_prefix": pd.Series(dtype="int64"),
        "seller_city": pd.Series(dtype="str"),
        "seller_state": pd.Series(dtype="str"),
    })

    validated = SELLERS_CONTRACT.validate(empty_df, lazy=True)
    assert validated.empty
