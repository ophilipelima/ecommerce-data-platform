import pandas as pd
import pandera.pandas as pa
import pytest

from contracts.payments_contract import PAYMENTS_CONTRACT, valid_schema


@pytest.fixture
def valid_payments_df() -> pd.DataFrame:
    return pd.DataFrame({
        "order_id": ["order1", "order1", "order2"],
        "payment_sequential": [1, 2, 1],
        "payment_type": ["credit_card", "voucher", "boleto"],
        "payment_installments": [3, 1, 1],
        "payment_value": [120.50, 20.00, 85.00],
    })


def test_valid_payments_schema(valid_payments_df):
    validated = valid_schema(valid_payments_df)

    assert len(validated) == 3
    assert list(validated.columns) == [
        "order_id",
        "payment_sequential",
        "payment_type",
        "payment_installments",
        "payment_value",
    ]


def test_invalid_payment_type_raises(valid_payments_df):
    df = valid_payments_df.copy()
    df.loc[0, "payment_type"] = "pix"

    with pytest.raises((pa.errors.SchemaError, pa.errors.SchemaErrors)):
        valid_schema(df)


def test_duplicate_composite_key_raises(valid_payments_df):
    df = valid_payments_df.copy()
    # Duplica a chave composta (order_id="order1", payment_sequential=1)
    df.loc[2, "order_id"] = "order1"
    df.loc[2, "payment_sequential"] = 1

    with pytest.raises((pa.errors.SchemaError, pa.errors.SchemaErrors)):
        valid_schema(df)


def test_null_payment_value_raises(valid_payments_df):
    df = valid_payments_df.copy()
    df.loc[1, "payment_value"] = None

    with pytest.raises((pa.errors.SchemaError, pa.errors.SchemaErrors)):
        valid_schema(df)


def test_strict_mode_rejects_extra_column(valid_payments_df):
    df = valid_payments_df.copy()
    df["extra_col"] = "unexpected"

    with pytest.raises((pa.errors.SchemaError, pa.errors.SchemaErrors)):
        valid_schema(df)


def test_coerce_false_rejects_wrong_dtype(valid_payments_df):
    df = valid_payments_df.copy()
    # payment_value está como int (100), e o schema exige float com coerce=False
    df["payment_value"] = df["payment_value"].astype(int)

    with pytest.raises((pa.errors.SchemaError, pa.errors.SchemaErrors)):
        valid_schema(df)


def test_missing_required_column_raises(valid_payments_df):
    df = valid_payments_df.drop(columns=["payment_type"])

    with pytest.raises((pa.errors.SchemaError, pa.errors.SchemaErrors)):
        valid_schema(df)


def test_empty_dataframe_with_expected_dtypes():
    empty_df = pd.DataFrame({
        "order_id": pd.Series(dtype="str"),
        "payment_sequential": pd.Series(dtype="int64"),
        "payment_type": pd.Series(dtype="str"),
        "payment_installments": pd.Series(dtype="int64"),
        "payment_value": pd.Series(dtype="float64"),
    })

    validated = PAYMENTS_CONTRACT.validate(empty_df)
    assert validated.empty
