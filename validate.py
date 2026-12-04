
def validate_sales_data(sales_data):
    """Validate cleaned sales data before loading."""

    required_columns = [
        "order_id",
        "order_date",
        "customer_name",
        "product",
        "category",
        "region",
        "quantity",
        "unit_price",
        "discount",
        "total_sales"
    ]

    # Check required columns
    missing_columns = [
        column for column in required_columns
        if column not in sales_data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    # Check empty values
    if sales_data[required_columns].isnull().any().any():
        raise ValueError("Dataset contains missing values.")

    # Check duplicate order IDs
    if sales_data["order_id"].duplicated().any():
        raise ValueError("Duplicate order IDs detected.")

    # Check numerical rules
    if (sales_data["quantity"] <= 0).any():
        raise ValueError("Invalid quantity detected.")

    if (sales_data["unit_price"] < 0).any():
        raise ValueError("Invalid unit price detected.")

    if not sales_data["discount"].between(0, 1).all():
        raise ValueError("Invalid discount detected.")

    print("Data quality validation passed.")

    return True
