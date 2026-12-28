import math
from pathlib import Path

import pandas as pd


DATA_FILE = Path(__file__).parent / "data.csv"


# Default shelf targets can be adjusted from the dashboard.
DEFAULT_TARGETS = {
    "Dairy": 8,
    "Chocolate": 6,
    "Snacks": 5,
    "Beverages": 6,
    "Bakery": 8,
    "Sweets": 5
}


FESTIVAL_CATEGORIES = ["Chocolate", "Sweets", "Snacks"]


REQUIRED_COLUMNS = [
    "product_id",
    "product_name",
    "category",
    "visible_stock",
    "unit",
    "observation_date",
    "source_photo"
]


def load_data(file_path=DATA_FILE):

    try:
        data = pd.read_csv(file_path, dtype=str)

    except FileNotFoundError:
        raise ValueError("Inventory file was not found.")

    except pd.errors.EmptyDataError:
        raise ValueError("The inventory file is empty.")

    except pd.errors.ParserError:
        raise ValueError("Invalid CSV format.")

    except UnicodeDecodeError:
        raise ValueError("Please use a UTF-8 encoded CSV file.")

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            "Missing columns: " + ", ".join(missing_columns)
        )

    if data.empty:
        raise ValueError("No inventory records found.")

    return data


def validate_data(data):

    valid_rows = []
    errors = []
    product_ids = set()

    for row_number, record in enumerate(
        data.to_dict(orient="records"), start=2
    ):

        # Remove unnecessary spaces
        for column in REQUIRED_COLUMNS:
            if pd.notna(record[column]):
                record[column] = str(record[column]).strip()

        # Check for missing values
        if any(
            pd.isna(record[column]) or record[column] == ""
            for column in REQUIRED_COLUMNS
        ):
            errors.append(
                f"Row {row_number}: Missing required value."
            )
            continue

        product_id = record["product_id"]
        product_name = record["product_name"]

        # Check for duplicate products
        if product_id in product_ids:
            errors.append(
                f"Row {row_number}: Duplicate product ID {product_id}."
            )
            continue

        # Validate stock quantity
        try:
            stock = int(record["visible_stock"])

        except (ValueError, TypeError):
            errors.append(
                f"Row {row_number}: Invalid stock for {product_name}."
            )
            continue

        if stock < 0:
            errors.append(
                f"Row {row_number}: Stock cannot be negative."
            )
            continue

        # Validate product category
        if record["category"] not in DEFAULT_TARGETS:
            errors.append(
                f"Row {row_number}: Unknown product category."
            )
            continue

        # Validate observation date
        date = pd.to_datetime(
            record["observation_date"],
            format="%Y-%m-%d",
            errors="coerce"
        )

        if pd.isna(date):
            errors.append(
                f"Row {row_number}: Invalid observation date."
            )
            continue

        record["visible_stock"] = stock

        product_ids.add(product_id)
        valid_rows.append(record)

    clean_data = pd.DataFrame(
        valid_rows,
        columns=data.columns
    )

    return clean_data, errors


def calculate_restock(current_stock, target_stock):

    return max(0, target_stock - current_stock)


def get_priority(current_stock, target_stock):

    if current_stock >= target_stock:
        return "Sufficient"

    if current_stock == 0:
        return "Out of Stock"

    if current_stock <= target_stock * 0.30:
        return "High"

    if current_stock <= target_stock * 0.60:
        return "Medium"

    return "Low"


def generate_recommendations(
    data,
    targets=None,
    festival_mode=False,
    festival_increase=25
):

    if targets is None:
        targets = DEFAULT_TARGETS

    if festival_increase < 0:
        raise ValueError(
            "Festival increase cannot be negative."
        )

    result = data.copy()

    target_values = []
    restock_values = []
    priorities = []

    for _, row in result.iterrows():

        category = row["category"]
        current_stock = int(row["visible_stock"])

        target = targets.get(
            category,
            DEFAULT_TARGETS[category]
        )

        if target < 0:
            raise ValueError(
                "Target stock cannot be negative."
            )

        # Increase targets for selected festive products
        if festival_mode and category in FESTIVAL_CATEGORIES:
            target = math.ceil(
                target * (1 + festival_increase / 100)
            )

        restock = calculate_restock(
            current_stock,
            target
        )

        priority = get_priority(
            current_stock,
            target
        )

        target_values.append(target)
        restock_values.append(restock)
        priorities.append(priority)

    result["target_stock"] = target_values
    result["restock_quantity"] = restock_values
    result["priority"] = priorities

    # Display urgent products first
    priority_order = {
        "Out of Stock": 0,
        "High": 1,
        "Medium": 2,
        "Low": 3,
        "Sufficient": 4
    }

    result["priority_order"] = result["priority"].map(
        priority_order
    )

    result = result.sort_values(
        by=["priority_order", "restock_quantity"],
        ascending=[True, False]
    )

    result = result.drop(columns=["priority_order"])

    return result.reset_index(drop=True)


def get_summary(data):

    return {
        "total_products": len(data),

        "needs_restock": int(
            (data["restock_quantity"] > 0).sum()
        ),

        "high_priority": int(
            data["priority"].isin(
                ["High", "Out of Stock"]
            ).sum()
        ),

        "sufficient_stock": int(
            (data["priority"] == "Sufficient").sum()
        ),

        "total_restock_units": int(
            data["restock_quantity"].sum()
        )
    }


# Run directly to check inventory calculations
if __name__ == "__main__":

    try:
        inventory = load_data()

        clean_inventory, errors = validate_data(inventory)

        if errors:
            print("\nData validation warnings:\n")

            for error in errors:
                print(error)

        if clean_inventory.empty:
            print("No valid inventory records available.")

        else:
            recommendations = generate_recommendations(
                clean_inventory
            )

            summary = get_summary(recommendations)

            print("\nStockMate - Restock Recommendations\n")

            print(
                recommendations[
                    [
                        "product_name",
                        "visible_stock",
                        "target_stock",
                        "restock_quantity",
                        "priority"
                    ]
                ].to_string(index=False)
            )

            print("\nInventory Summary\n")

            for key, value in summary.items():

                label = key.replace("_", " ").title()

                print(f"{label}: {value}")

    except ValueError as error:
        print(f"Error: {error}")