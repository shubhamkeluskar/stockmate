import math
from datetime import date, datetime
from pathlib import Path

import pandas as pd


DATA_FILE = Path(__file__).parent / "data.csv"


DEFAULT_TARGETS = {
    "Dairy": 8,
    "Chocolate": 6,
    "Snacks": 5,
    "Beverages": 6,
    "Bakery": 8,
    "Sweets": 5
}


DEMAND_MULTIPLIERS = {
    "High": 1.5,
    "Medium": 1.0,
    "Low": 0.5
}


FESTIVAL_CATEGORIES = [
    "Chocolate",
    "Sweets",
    "Snacks"
]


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

        for column in REQUIRED_COLUMNS:

            if pd.notna(record[column]):
                record[column] = str(record[column]).strip()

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

        if product_id in product_ids:
            errors.append(
                f"Row {row_number}: Duplicate product ID."
            )
            continue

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

        if record["category"] not in DEFAULT_TARGETS:
            errors.append(
                f"Row {row_number}: Unknown product category."
            )
            continue

        observation_date = pd.to_datetime(
            record["observation_date"],
            format="%Y-%m-%d",
            errors="coerce"
        )

        if pd.isna(observation_date):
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


def calculate_target(
    base_target,
    demand_level="Medium",
    festival_mode=False,
    festival_increase=25,
    category=""
):

    if base_target < 0:
        raise ValueError("Target stock cannot be negative.")

    if demand_level not in DEMAND_MULTIPLIERS:
        raise ValueError("Invalid demand level.")

    if festival_increase < 0:
        raise ValueError("Festival increase cannot be negative.")

    target = base_target * DEMAND_MULTIPLIERS[demand_level]

    if festival_mode and category in FESTIVAL_CATEGORIES:

        target = target * (100 + festival_increase) / 100

    return math.ceil(target)


def check_expiry(
    expiry_date,
    reference_date=None,
    warning_days=7
):

    if warning_days < 0:
        raise ValueError("Warning days cannot be negative.")

    if pd.isna(expiry_date) or str(expiry_date).strip() == "":
        return "Unknown"

    if reference_date is None:
        reference_date = date.today()

    if isinstance(reference_date, str):
        reference_date = date.fromisoformat(reference_date)

    if isinstance(reference_date, datetime):
        reference_date = reference_date.date()

    try:
        expiry = date.fromisoformat(
            str(expiry_date).strip()
        )

    except ValueError:
        raise ValueError(
            "Invalid expiry date. Use YYYY-MM-DD."
        )

    remaining_days = (expiry - reference_date).days

    if remaining_days < 0:
        return "Expired"

    if remaining_days == 0:
        return "Expires Today"

    if remaining_days <= warning_days:
        return "Near Expiry"

    return "Within Date"


def generate_recommendations(
    data,
    targets=None,
    festival_mode=False,
    festival_increase=25,
    product_settings=None,
    warning_days=7,
    reference_date=None
):

    if targets is None:
        targets = DEFAULT_TARGETS

    if product_settings is None:
        product_settings = {}

    result = data.copy()

    target_values = []
    restock_values = []
    priorities = []
    demand_values = []
    reserve_values = []
    total_values = []
    expiry_values = []
    actions = []
    shelf_refills = []
    purchase_values = []

    for _, row in result.iterrows():

        product_id = row["product_id"]
        category = row["category"]
        visible_stock = int(row["visible_stock"])

        settings = product_settings.get(product_id, {})

        demand = settings.get("demand", "Medium")
        reserve = settings.get("reserve_stock")
        expiry_date = settings.get("expiry_date")
        return_allowed = settings.get("return_allowed", False)

        if reserve is not None:

            if (
                isinstance(reserve, bool)
                or not isinstance(reserve, int)
                or reserve < 0
            ):
                raise ValueError(
                    f"Invalid reserve stock for {product_id}."
                )

        base_target = targets.get(
            category,
            DEFAULT_TARGETS[category]
        )

        target = calculate_target(
            base_target,
            demand,
            festival_mode,
            festival_increase,
            category
        )

        expiry_status = check_expiry(
            expiry_date,
            reference_date,
            warning_days
        )

        shelf_shortage = calculate_restock(
            visible_stock,
            target
        )

        priority = get_priority(
            visible_stock,
            target
        )

        total_stock = None
        refill_quantity = None
        purchase_quantity = None

        if reserve is not None:

            total_stock = visible_stock + reserve

            refill_quantity = min(
                reserve,
                shelf_shortage
            )

            purchase_quantity = calculate_restock(
                total_stock,
                target
            )

        if expiry_status == "Expired":

            action = "Remove from sale and review stock"
            priority = "Expired"
            shelf_shortage = 0
            refill_quantity = None
            purchase_quantity = None

        elif expiry_status in ["Expires Today", "Near Expiry"]:

            priority = "Review"

            if return_allowed:
                action = "Check supplier return deadline"

            elif demand == "Low":
                action = "Review expiry before ordering"

            else:
                action = "Review dated stock"

            shelf_shortage = 0
            refill_quantity = None
            purchase_quantity = None

        elif shelf_shortage == 0:

            action = "Stock sufficient"

        elif reserve is None:

            action = "Check reserve stock"

        elif purchase_quantity == 0:

            action = "Refill from reserve"

        elif refill_quantity > 0:

            action = "Refill and review purchase"

        elif demand == "High":

            action = "Prioritise replenishment"

        else:

            action = "Review purchase quantity"

        target_values.append(target)
        restock_values.append(shelf_shortage)
        priorities.append(priority)
        demand_values.append(demand)
        reserve_values.append(reserve)
        total_values.append(total_stock)
        expiry_values.append(expiry_status)
        actions.append(action)
        shelf_refills.append(refill_quantity)
        purchase_values.append(purchase_quantity)

    result["demand_level"] = demand_values

    result["reserve_stock"] = pd.array(
        reserve_values, dtype="Int64"
    )

    result["total_stock"] = pd.array(
        total_values, dtype="Int64"
    )

    result["target_stock"] = target_values
    result["restock_quantity"] = restock_values

    result["refill_from_reserve"] = pd.array(
        shelf_refills, dtype="Int64"
    )

    result["purchase_quantity"] = pd.array(
        purchase_values, dtype="Int64"
    )

    result["expiry_status"] = expiry_values
    result["priority"] = priorities
    result["recommended_action"] = actions

    priority_order = {
        "Expired": 0,
        "Review": 1,
        "Out of Stock": 2,
        "High": 3,
        "Medium": 4,
        "Low": 5,
        "Sufficient": 6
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
        ),

        "expiry_review": int(
            data["expiry_status"].isin(
                ["Expired", "Expires Today", "Near Expiry"]
            ).sum()
        ),

        "reserve_unknown": int(
            data["reserve_stock"].isna().sum()
        ),

        "known_purchase_units": int(
            data["purchase_quantity"].sum()
        )
    }


if __name__ == "__main__":

    try:

        inventory = load_data()

        clean_inventory, errors = validate_data(inventory)

        if errors:

            print("\nValidation warnings:")

            for error in errors:
                print(error)

        if clean_inventory.empty:

            print("No valid records available.")

        else:

            recommendations = generate_recommendations(
                clean_inventory
            )

            summary = get_summary(recommendations)

            print("\nStockMate - Inventory Recommendations\n")

            print(
                recommendations[
                    [
                        "product_name",
                        "visible_stock",
                        "target_stock",
                        "restock_quantity",
                        "priority",
                        "recommended_action"
                    ]
                ].to_string(index=False)
            )

            print("\nInventory Summary\n")

            for key, value in summary.items():

                label = key.replace("_", " ").title()

                print(f"{label}: {value}")

    except ValueError as error:

        print(f"Error: {error}")