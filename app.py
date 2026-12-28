import streamlit as st

from analysis import (
    load_data,
    validate_data,
    generate_recommendations,
    get_summary,
    DEFAULT_TARGETS
)


st.set_page_config(
    page_title="StockMate | Inventory Planner",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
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
    padding: 18px;
    margin-bottom: 8px;
}

[data-testid="stMetricValue"] {
    font-size: 30px;
    font-weight: 600;
}

.brand {
    font-size: 32px;
    font-weight: 750;
    color: #14B8A6;
    margin-bottom: 0px;
}

</style>
""", unsafe_allow_html=True)


# Sidebar
with st.sidebar:

    st.markdown(
        '<div class="brand">StockMate</div>',
        unsafe_allow_html=True
    )

    st.caption("Inventory & Restock Planner")

    st.divider()

    st.subheader("Inventory Data")

    uploaded_file = st.file_uploader(
        "Upload inventory CSV",
        type=["csv"]
    )

    st.caption("Uses the shop dataset by default.")

    st.divider()

    st.subheader("Demand Settings")

    festival_mode = st.toggle(
        "Festival Mode",
        value=False
    )

    festival_increase = st.slider(
        "Expected demand increase (%)",
        min_value=0,
        max_value=100,
        value=25,
        step=5,
        disabled=not festival_mode
    )

    if festival_mode:
        st.info(
            "Applies to chocolates, sweets and snacks."
        )

    st.divider()

    st.subheader("Shelf Stock Targets")

    st.caption(
        "Set the desired stock per product."
    )

    targets = {}

    for category, default_value in DEFAULT_TARGETS.items():

        targets[category] = st.number_input(
            category,
            min_value=0,
            max_value=10000,
            value=default_value,
            step=1
        )

    st.divider()

    st.caption("StockMate | Version 1.0")


# Read inventory
try:

    if uploaded_file is not None:
        inventory = load_data(uploaded_file)
    else:
        inventory = load_data()

    clean_data, errors = validate_data(inventory)

except ValueError as error:

    st.error(str(error))
    st.stop()


# Dashboard heading
st.title("Inventory Overview")

if uploaded_file is None:

    st.caption(
        "Aai Bakery & General Stores • "
        "Kokan Nagar, Bhandup West, Mumbai"
    )

else:

    st.caption(f"Uploaded dataset: {uploaded_file.name}")


# Validation handling
if errors:

    st.warning(
        f"{len(errors)} invalid record(s) excluded."
    )

    with st.expander("View validation details"):

        for error in errors:
            st.write(error)


if clean_data.empty:

    st.error("No valid inventory records available.")
    st.stop()


# Calculate inventory recommendations
normal_data = generate_recommendations(
    clean_data,
    targets=targets,
    festival_mode=False
)

recommendations = generate_recommendations(
    clean_data,
    targets=targets,
    festival_mode=festival_mode,
    festival_increase=festival_increase
)

summary = get_summary(recommendations)
normal_summary = get_summary(normal_data)


dates = sorted(
    clean_data["observation_date"].unique()
)

if len(dates) == 1:
    st.caption(f"Stock observed on {dates[0]}")
else:
    st.caption(f"Observation dates: {dates[0]} to {dates[-1]}")


st.info(
    "Recommendations use visible shelf quantities and "
    "adjustable targets. Check reserve stock before purchasing."
)


if festival_mode:

    extra_units = (
        summary["total_restock_units"]
        - normal_summary["total_restock_units"]
    )

    st.success(
        f"Festival mode enabled • "
        f"{extra_units} additional units suggested."
    )


# Summary cards
col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        "Total Products",
        summary["total_products"]
    )

with col2:
    st.metric(
        "Needs Restock",
        summary["needs_restock"]
    )

with col3:
    st.metric(
        "High Priority",
        summary["high_priority"]
    )

with col4:
    st.metric(
        "Sufficient Stock",
        summary["sufficient_stock"]
    )

with col5:
    st.metric(
        "Suggested Units",
        summary["total_restock_units"]
    )


st.divider()


tab1, tab2, tab3 = st.tabs([
    "Restock Planner",
    "Inventory Insights",
    "Source Data"
])


# Restock planner
with tab1:

    st.subheader("Restock Recommendations")

    st.caption(
        "Review products according to their replenishment priority."
    )

    filter1, filter2, filter3 = st.columns([2, 1, 1])

    with filter1:

        search = st.text_input(
            "Search Product",
            placeholder="Enter product name"
        )

    with filter2:

        categories = ["All Categories"] + sorted(
            recommendations["category"].unique().tolist()
        )

        selected_category = st.selectbox(
            "Category",
            categories
        )

    with filter3:

        selected_priority = st.selectbox(
            "Priority",
            [
                "All Priorities",
                "Out of Stock",
                "High",
                "Medium",
                "Low",
                "Sufficient"
            ]
        )


    filtered_data = recommendations.copy()


    if search.strip():

        filtered_data = filtered_data[
            filtered_data["product_name"].str.contains(
                search.strip(),
                case=False,
                na=False,
                regex=False
            )
        ]


    if selected_category != "All Categories":

        filtered_data = filtered_data[
            filtered_data["category"] == selected_category
        ]


    if selected_priority != "All Priorities":

        filtered_data = filtered_data[
            filtered_data["priority"] == selected_priority
        ]


    st.caption(
        f"Showing {len(filtered_data)} of "
        f"{len(recommendations)} products"
    )


    def highlight_priority(value):

        colors = {
            "Out of Stock":
                "background-color: #991B1B; color: white",

            "High":
                "background-color: #FEE2E2; color: #991B1B",

            "Medium":
                "background-color: #FEF3C7; color: #92400E",

            "Low":
                "background-color: #DBEAFE; color: #1E40AF",

            "Sufficient":
                "background-color: #DCFCE7; color: #166534"
        }

        return colors.get(value, "")


    display_data = filtered_data[
        [
            "product_name",
            "category",
            "unit",
            "visible_stock",
            "target_stock",
            "restock_quantity",
            "priority"
        ]
    ].copy()


    display_data.columns = [
        "Product",
        "Category",
        "Unit",
        "Visible Stock",
        "Target Stock",
        "Restock Qty",
        "Priority"
    ]


    if display_data.empty:

        st.info("No products match the selected filters.")

    else:

        styled_table = display_data.style.map(
            highlight_priority,
            subset=["Priority"]
        )

        st.dataframe(
            styled_table,
            width="stretch",
            hide_index=True,
            height=450
        )


        restock_list = filtered_data[
            filtered_data["restock_quantity"] > 0
        ].copy()


        st.download_button(
            label="Download Restock List",
            data=restock_list.to_csv(
                index=False
            ).encode("utf-8"),
            file_name="stockmate_restock_list.csv",
            mime="text/csv",
            type="primary",
            disabled=restock_list.empty
        )


    with st.expander("How is restock priority calculated?"):

        st.markdown("""
        | Stock availability | Priority |
        |---|---|
        | Zero stock with a positive target | Out of Stock |
        | Up to 30% | High |
        | Above 30% to 60% | Medium |
        | Above 60% but below target | Low |
        | Target reached or exceeded | Sufficient |
        """)

        st.caption(
            "A zero target means no replenishment is required."
        )


# Inventory insights
with tab2:

    st.subheader("Inventory Insights")

    left, right = st.columns(2, gap="large")


    with left:

        st.markdown("#### Shelf Availability")

        st.caption("Visible stock compared with target stock.")

        category_stock = recommendations.groupby(
            "category"
        )[
            ["visible_stock", "target_stock"]
        ].sum()


        for category, row in category_stock.iterrows():

            current = int(row["visible_stock"])
            target = int(row["target_stock"])

            percentage = (
                min(current / target, 1.0)
                if target > 0 else 1.0
            )

            st.write(
                f"**{category}** — {current} / {target} units"
            )

            st.progress(float(percentage))

            st.caption(
                f"{percentage * 100:.1f}% of target covered"
            )


    with right:

        st.markdown("#### Restock by Category")

        st.caption("Share of total suggested restock units.")

        category_restock = recommendations.groupby(
            "category"
        )["restock_quantity"].sum()

        total_units = summary["total_restock_units"]


        for category, units in category_restock.items():

            percentage = (
                units / total_units
                if total_units > 0 else 0
            )

            st.write(
                f"**{category}** — {int(units)} units"
            )

            st.progress(float(percentage))

            st.caption(
                f"{percentage * 100:.1f}% of suggested units"
            )


    st.divider()

    st.markdown("#### Priority Distribution")

    priorities = [
        "Out of Stock",
        "High",
        "Medium",
        "Low",
        "Sufficient"
    ]


    for priority in priorities:

        count = int(
            (recommendations["priority"] == priority).sum()
        )

        percentage = count / len(recommendations)

        st.write(f"**{priority}** — {count} products")

        st.progress(float(percentage))


    st.divider()

    st.markdown("#### Top 5 Restock Requirements")

    top_products = recommendations.nlargest(
        5, "restock_quantity"
    )

    for _, row in top_products.iterrows():

        st.write(
            f"**{row['product_name']}** — "
            f"{row['restock_quantity']} units"
        )


    if festival_mode:

        st.divider()

        st.markdown("#### Normal vs Festival Demand")

        normal_col, festival_col, difference_col = st.columns(3)

        normal_col.metric(
            "Normal Restock",
            normal_summary["total_restock_units"]
        )

        festival_col.metric(
            "Festival Restock",
            summary["total_restock_units"]
        )

        difference_col.metric(
            "Additional Units",
            extra_units
        )

        st.caption(
            "Festival demand is a configurable planning scenario."
        )


# Source data
with tab3:

    st.subheader("Source Inventory Data")

    st.caption("Original records loaded from the CSV file.")

    st.dataframe(
        inventory,
        width="stretch",
        hide_index=True
    )


    st.markdown("#### Data Validation Summary")

    valid_col, invalid_col = st.columns(2)

    with valid_col:

        st.metric(
            "Valid Records",
            len(clean_data)
        )

    with invalid_col:

        st.metric(
            "Invalid Records",
            len(errors)
        )


    with st.expander("About this dataset"):

        st.write(
            "The original dataset contains visible product "
            "quantities from a local shop visit."
        )

        st.write(
            "Additional stock may be stored elsewhere in the shop."
        )

        st.write(
            "Stock targets and festival adjustments are "
            "configurable assumptions."
        )

        st.write(
            "Historical sales data is not included."
        )


st.divider()

st.caption("StockMate • Local Inventory Planning Tool")