import sqlite3
from datetime import date

import pandas as pd
import streamlit as st

from analysis import (
    load_data,
    validate_data,
    generate_recommendations,
    get_priority,
    DEFAULT_TARGETS
)

from database import (
    initialize_database,
    get_saved_products,
    DB_PATH
)


st.set_page_config(
    page_title="StockMate",
    page_icon="📦",
    layout="wide"
)


st.markdown("""
<style>

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stMetric"] {
    border: 1px solid #64748b55;
    border-radius: 12px;
    padding: 16px;
    margin-bottom: 10px;
}

[data-testid="stMetricValue"] {
    font-size: 30px;
    font-weight: 600;
}

.brand {
    font-size: 32px;
    color: #14B8A6;
    font-weight: 750;
}

</style>
""", unsafe_allow_html=True)


# Initialize local database
try:
    initialize_database()
    saved_products = get_saved_products()

except sqlite3.Error as error:
    st.error(f"Database error: {error}")
    st.stop()


# Sidebar
with st.sidebar:

    st.markdown(
        '<div class="brand">StockMate</div>',
        unsafe_allow_html=True
    )

    st.caption("Inventory & Restock Planner")

    st.divider()

    festival_mode = st.toggle(
        "Festival Mode",
        value=False
    )

    festival_increase = st.slider(
        "Demand increase (%)",
        0, 100, 25, 5,
        disabled=not festival_mode
    )

    st.divider()

    st.subheader("Stock Targets")

    targets = {}

    for category, value in DEFAULT_TARGETS.items():

        targets[category] = st.number_input(
            category,
            min_value=0,
            max_value=10000,
            value=value,
            step=1
        )

    st.divider()

    warning_days = st.slider(
        "Expiry warning period",
        1, 30, 7
    )

    st.caption("StockMate | Version 2.0")


# Read original inventory
try:

    inventory = load_data()

    clean_data, errors = validate_data(inventory)

except ValueError as error:

    st.error(str(error))
    st.stop()


if errors:

    with st.expander("Invalid inventory records"):

        for error in errors:
            st.warning(error)


if clean_data.empty:

    st.error("No valid inventory records available.")
    st.stop()


st.title("Inventory Overview")

st.caption(
    "Aai Bakery & General Stores • "
    "Kokan Nagar, Bhandup West, Mumbai"
)


if "saved_message" in st.session_state:

    st.success(st.session_state.pop("saved_message"))


# Prepare inventory editor
rows = []

for _, row in clean_data.iterrows():

    product_id = row["product_id"]

    saved = saved_products.get(product_id, {})

    if saved and saved["product_name"] != row["product_name"]:
        saved = {}

    rows.append({

        "ID": product_id,

        "Product": row["product_name"],

        "Shelf Stock": saved.get(
            "shelf_stock",
            int(row["visible_stock"])
        ),

        "Reserve Stock": saved.get(
            "reserve_stock",
            None
        ),

        "Demand": saved.get(
            "demand",
            "Medium"
        ),

        "Expiry Date": saved.get(
            "expiry_date"
        ) or "",

        "Return Allowed": bool(
            saved.get("return_allowed", False)
        )
    })


editor_data = pd.DataFrame(rows)

editor_data["Reserve Stock"] = pd.array(
    editor_data["Reserve Stock"],
    dtype="Int64"
)


# Bulk database update
def save_inventory(edited_data):

    records = []

    for _, row in edited_data.iterrows():

        shelf = row["Shelf Stock"]
        reserve = row["Reserve Stock"]

        if pd.isna(shelf) or shelf < 0:

            raise ValueError(
                f"Invalid shelf stock for {row['Product']}"
            )

        if not pd.isna(reserve) and reserve < 0:

            raise ValueError(
                f"Invalid reserve stock for {row['Product']}"
            )

        expiry = row["Expiry Date"]

        if pd.isna(expiry) or str(expiry).strip() == "":
            expiry = None

        else:

            try:

                expiry = date.fromisoformat(
                    str(expiry).strip()
                ).isoformat()

            except ValueError:

                raise ValueError(
                    f"Invalid expiry date for {row['Product']}. "
                    "Use YYYY-MM-DD."
                )

        records.append((
            row["ID"],
            row["Product"],
            int(shelf),
            None if pd.isna(reserve) else int(reserve),
            row["Demand"],
            expiry,
            int(row["Return Allowed"])
        ))


    with sqlite3.connect(DB_PATH) as connection:

        connection.executemany("""
            INSERT INTO inventory_updates (
                product_id,
                product_name,
                shelf_stock,
                reserve_stock,
                demand,
                expiry_date,
                return_allowed
            )

            VALUES (?, ?, ?, ?, ?, ?, ?)

            ON CONFLICT(product_id)
            DO UPDATE SET
                product_name = excluded.product_name,
                shelf_stock = excluded.shelf_stock,
                reserve_stock = excluded.reserve_stock,
                demand = excluded.demand,
                expiry_date = excluded.expiry_date,
                return_allowed = excluded.return_allowed,
                updated_at = CURRENT_TIMESTAMP

        """, records)


# Editable inventory table
with st.expander(
    "✏️ Edit Inventory — Update All Products",
    expanded=False
):

    st.caption(
        "Edit quantities directly in the table. "
        "Leave unknown reserve stock blank."
    )

    with st.form("inventory_form"):

        edited_data = st.data_editor(

            editor_data,

            column_config={

                "Shelf Stock": st.column_config.NumberColumn(
                    "Shelf Stock",
                    min_value=0,
                    step=1,
                    required=True
                ),

                "Reserve Stock": st.column_config.NumberColumn(
                    "Reserve Stock",
                    min_value=0,
                    step=1
                ),

                "Demand": st.column_config.SelectboxColumn(
                    "Demand",
                    options=["High", "Medium", "Low"],
                    required=True
                ),

                "Expiry Date": st.column_config.TextColumn(
                    "Expiry Date (YYYY-MM-DD)"
                ),

                "Return Allowed": st.column_config.CheckboxColumn(
                    "Return Allowed"
                )
            },

            disabled=["ID", "Product"],

            hide_index=True,

            width="stretch",

            height=600
        )


        save_button = st.form_submit_button(
            "Save All Changes",
            type="primary"
        )


        if save_button:

            try:

                save_inventory(edited_data)

                st.session_state["saved_message"] = (
                    "Inventory updated successfully."
                )

                st.rerun()

            except (ValueError, sqlite3.Error) as error:

                st.error(str(error))


# Apply saved inventory
working_data = clean_data.copy()

settings = {}

for index, row in editor_data.iterrows():

    product_id = row["ID"]

    working_data.at[index, "visible_stock"] = int(
        row["Shelf Stock"]
    )

    reserve = row["Reserve Stock"]

    settings[product_id] = {

        "reserve_stock": (
            None if pd.isna(reserve)
            else int(reserve)
        ),

        "demand": row["Demand"],

        "expiry_date": row["Expiry Date"] or None,

        "return_allowed": bool(row["Return Allowed"])
    }


# Generate recommendations
try:

    result = generate_recommendations(
        working_data,
        targets=targets,
        festival_mode=festival_mode,
        festival_increase=festival_increase,
        product_settings=settings,
        warning_days=warning_days
    )

except ValueError as error:

    st.error(str(error))
    st.stop()


def calculate_status(row):

    if row["expiry_status"] == "Expired":
        return "Expired"

    if row["expiry_status"] in [
        "Near Expiry",
        "Expires Today"
    ]:
        return "Review"

    if pd.isna(row["reserve_stock"]):

        if row["visible_stock"] >= row["target_stock"]:
            return "Sufficient"

        return "Check Stock"

    return get_priority(
        int(row["total_stock"]),
        int(row["target_stock"])
    )


result["status"] = result.apply(
    calculate_status,
    axis=1
)


status_order = {
    "Expired": 0,
    "Review": 1,
    "Out of Stock": 2,
    "High": 3,
    "Medium": 4,
    "Low": 5,
    "Check Stock": 6,
    "Sufficient": 7
}


result["sort_order"] = result["status"].map(
    status_order
)

result = result.sort_values(
    ["sort_order", "purchase_quantity"],
    ascending=[True, False]
)


# Summary cards
total_products = len(result)

needs_purchase = int(
    (result["purchase_quantity"] > 0).sum()
)

sufficient = int(
    (result["status"] == "Sufficient").sum()
)

high_priority = int(
    result["status"].isin(
        ["High", "Out of Stock"]
    ).sum()
)

expiry_review = int(
    result["status"].isin(
        ["Expired", "Review"]
    ).sum()
)

unknown = int(
    (result["status"] == "Check Stock").sum()
)


if festival_mode:

    st.success(
        f"Festival mode enabled with "
        f"{festival_increase}% adjustment."
    )


if unknown:

    st.info(
        f"{unknown} products need reserve stock confirmation."
    )


a, b, c, d, e = st.columns(5)

a.metric("Total Products", total_products)

b.metric("Needs Purchase", needs_purchase)

c.metric("High Priority", high_priority)

d.metric("Sufficient Stock", sufficient)

e.metric("Expiry Review", expiry_review)


st.divider()


tab1, tab2, tab3 = st.tabs([
    "Inventory",
    "Insights",
    "Expiry Monitor"
])


def highlight_status(value):

    colors = {

        "Expired":
            "background-color: #991B1B; color: white",

        "Review":
            "background-color: #FED7AA; color: #9A3412",

        "Out of Stock":
            "background-color: #991B1B; color: white",

        "High":
            "background-color: #FEE2E2; color: #991B1B",

        "Medium":
            "background-color: #FEF3C7; color: #92400E",

        "Low":
            "background-color: #DBEAFE; color: #1E40AF",

        "Sufficient":
            "background-color: #DCFCE7; color: #166534",

        "Check Stock":
            "background-color: #E2E8F0; color: #334155"
    }

    return colors.get(value, "")


with tab1:

    st.subheader("Restock Recommendations")

    col1, col2, col3 = st.columns([2, 1, 1])

    with col1:

        search = st.text_input(
            "Search Product",
            placeholder="Enter product name"
        )

    with col2:

        category = st.selectbox(
            "Category",
            ["All"] + sorted(
                result["category"].unique().tolist()
            )
        )

    with col3:

        status = st.selectbox(
            "Status",
            ["All"] + list(status_order.keys())
        )


    filtered = result.copy()


    if search.strip():

        filtered = filtered[
            filtered["product_name"].str.contains(
                search.strip(),
                case=False,
                na=False,
                regex=False
            )
        ]


    if category != "All":

        filtered = filtered[
            filtered["category"] == category
        ]


    if status != "All":

        filtered = filtered[
            filtered["status"] == status
        ]


    table = filtered[
        [
            "product_name",
            "visible_stock",
            "reserve_stock",
            "total_stock",
            "target_stock",
            "purchase_quantity",
            "status"
        ]
    ].copy()


    table.columns = [
        "Product",
        "Shelf",
        "Reserve",
        "Total",
        "Target",
        "Buy Qty",
        "Status"
    ]


    st.caption(
        f"Showing {len(table)} of {total_products} products"
    )


    if table.empty:

        st.info("No matching products found.")

    else:

        st.dataframe(
            table.style.map(
                highlight_status,
                subset=["Status"]
            ),
            width="stretch",
            hide_index=True,
            height=480
        )


        st.download_button(
            "Download Inventory Report",
            data=table.to_csv(index=False).encode("utf-8"),
            file_name="stockmate_inventory.csv",
            mime="text/csv",
            type="primary"
        )


    with st.expander("How are quantities calculated?"):

        st.markdown("""
        - Total Stock = Shelf Stock + Reserve Stock
        - Buy Quantity = Target Stock minus Total Stock
        - High demand increases the base target by 50%.
        - Medium demand uses the standard target.
        - Low demand decreases the base target by 50%.

        Negative purchase quantities are treated as zero.

        Missing reserve quantities require confirmation.
        """)


with tab2:

    st.subheader("Inventory Insights")

    left, right = st.columns(2)

    with left:

        st.markdown("#### Demand Distribution")

        for level in ["High", "Medium", "Low"]:

            count = int(
                (result["demand_level"] == level).sum()
            )

            st.write(f"**{level}** — {count} products")

            st.progress(count / total_products)


    with right:

        st.markdown("#### Stock Availability")

        confirmed = result[
            result["total_stock"].notna()
            & ~result["status"].isin(
                ["Expired", "Review"]
            )
        ]

        if confirmed.empty:

            st.info("Enter reserve stock to view coverage.")

        else:

            grouped = confirmed.groupby("category")[
                ["total_stock", "target_stock"]
            ].sum()

            for name, row in grouped.iterrows():

                total = int(row["total_stock"])
                target = int(row["target_stock"])

                ratio = min(total / target, 1) if target else 1

                st.write(
                    f"**{name}** — {total} / {target} units"
                )

                st.progress(float(ratio))


    st.divider()

    st.subheader("Purchase List")

    purchase_list = result[
        result["purchase_quantity"] > 0
    ]

    if purchase_list.empty:

        st.info("No confirmed purchase requirements.")

    else:

        st.dataframe(
            purchase_list[
                [
                    "product_name",
                    "category",
                    "purchase_quantity",
                    "status"
                ]
            ],
            hide_index=True,
            width="stretch"
        )


with tab3:

    st.subheader("Expiry Monitor")

    review = result[
        result["status"].isin(["Expired", "Review"])
    ].copy()

    missing_dates = int(
        (result["expiry_status"] == "Unknown").sum()
    )

    st.caption(
        f"Expiry date unavailable for {missing_dates} products."
    )

    if review.empty:

        st.info("No entered expiry dates require review.")

    else:

        review["expiry_date"] = review["product_id"].map(
            lambda pid: settings[pid]["expiry_date"]
        )

        st.dataframe(
            review[
                [
                    "product_name",
                    "expiry_date",
                    "expiry_status",
                    "recommended_action"
                ]
            ],
            hide_index=True,
            width="stretch"
        )



st.divider()

st.caption("StockMate • Local Inventory Management")