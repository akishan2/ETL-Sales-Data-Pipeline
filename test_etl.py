import pandas as pd
import pytest

from etl.transform import transform_sales_data
from etl.validate import validate_sales_data


def sample_data():
    return pd.DataFrame({
        "order_id": [1001],
        "order_date": ["2026-01-05"],
        "customer_name": ["Arun"],
        "product": ["Laptop"],
        "category": ["Electronics"],
        "region": ["South"],
        "quantity": [2],
        "unit_price": [55000],
        "discount": [0.10]
    })


def test_transform_removes_duplicates():
    data = pd.concat(
        [sample_data(), sample_data()],
        ignore_index=True
    )

    result = transform_sales_data(data)

    assert len(result) == 1


def test_transform_calculates_revenue():
    result = transform_sales_data(sample_data())

    assert result.iloc[0]["total_sales"] == 99000


def test_transform_removes_invalid_quantity():
    data = sample_data()
    data["quantity"] = -2

    result = transform_sales_data(data)

    assert len(result) == 0


def test_transform_removes_missing_customer():
    data = sample_data()
    data["customer_name"] = None

    result = transform_sales_data(data)

    assert len(result) == 0


def test_transform_removes_invalid_date():
    data = sample_data()
    data["order_date"] = "invalid-date"

    result = transform_sales_data(data)

    assert len(result) == 0


def test_transform_removes_negative_price():
    data = sample_data()
    data["unit_price"] = -500

    result = transform_sales_data(data)

    assert len(result) == 0


def test_transform_removes_invalid_discount():
    data = sample_data()
    data["discount"] = 1.5

    result = transform_sales_data(data)

    assert len(result) == 0


def test_validation_accepts_clean_data():
    data = transform_sales_data(sample_data())

    assert validate_sales_data(data) is True


def test_validation_rejects_duplicate_orders():
    data = transform_sales_data(sample_data())
    data = pd.concat([data, data], ignore_index=True)

    with pytest.raises(ValueError, match="Duplicate order IDs"):
        validate_sales_data(data)