import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Sales Intelligence Dashboard",
    page_icon="📊",
    layout="wide"
)

# DESIGN
st.markdown("""
<style>
.stApp {
    background: #f6f7fb;
    color: #202938;
}

[data-testid="stSidebar"] {
    background: white;
    border-right: 1px solid #e5e7eb;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
}

h1 {
    font-size: 34px !important;
    font-weight: 700 !important;
    color: #182230;
}

.metric-box {
    background: white;
    padding: 22px;
    border: 1px solid #e5e7eb;
    border-radius: 12px;
    min-height: 120px;
}

.metric-label {
    font-size: 13px;
    color: #667085;
}

.metric-value {
    font-size: 27px;
    font-weight: 700;
    color: #182230;
    margin-top: 9px;
}

.insight-box {
    background: white;
    padding: 18px;
    border-left: 4px solid #7950f2;
    border-radius: 7px;
    margin-bottom: 12px;
}
</style>
""", unsafe_allow_html=True)

# COLORS
COLORS = [
    "#4776E6",
    "#8E54E9",
    "#12B886",
    "#F59F00",
    "#F06595",
    "#15AABF",
    "#7950F2",
    "#40C057",
    "#FF922B",
    "#339AF0"
]

# LOAD DATASET
FILE = Path(__file__).parent / "dataset" / "sales_data.csv"

@st.cache_data
def load_data():

    df = pd.read_csv(FILE)

    required = [
        "Order_ID",
        "Order_Date",
        "Product",
        "Category",
        "Region",
        "Quantity",
        "Sales",
        "Profit"
    ]

    missing = [c for c in required if c not in df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    df["Order_Date"] = pd.to_datetime(
        df["Order_Date"], errors="coerce"
    )

    for col in ["Sales", "Profit", "Quantity"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    return df.dropna(
        subset=["Order_Date", "Sales", "Profit", "Quantity"]
    )

try:
    df = load_data()
except Exception as e:
    st.error(f"Dataset error: {e}")
    st.stop()

if df.empty:
    st.error("No valid records found.")
    st.stop()

# HELPER FUNCTIONS
def money(value):
    return f"₹{value:,.2f}"


def metric(title, value):

    st.markdown(f"""
    <div class="metric-box">
        <div class="metric-label">{title}</div>
        <div class="metric-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)


def chart(fig, height=450):

    fig.update_layout(
        template="plotly_white",
        height=height,
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(size=13, color="#344054"),
        margin=dict(l=35, r=35, t=75, b=45),
        title=dict(font=dict(size=20), x=0.02),
        hoverlabel=dict(
            bgcolor="#182230",
            font_color="white"
        )
    )

    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(gridcolor="#edf0f5")

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displaylogo": False}
    )


def insight(message):
    st.markdown(
        f'<div class="insight-box">{message}</div>',
        unsafe_allow_html=True
    )

# =====================================
# SIDEBAR NAVIGATION
# =====================================

st.sidebar.title("Sales Intelligence")
st.sidebar.caption("BUSINESS ANALYTICS")
st.sidebar.divider()

page = st.sidebar.radio(
    "WORKSPACE",
    [
        "Executive Summary",
        "Overview",
        "Sales Analysis",
        "Product Analysis",
        "Regional Analysis",
        "Profit Analysis",
        "Data Explorer"
    ]
)

st.sidebar.divider()
st.sidebar.subheader("Data Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    sorted(df["Region"].dropna().unique()),
    default=sorted(df["Region"].dropna().unique())
)

categories = st.sidebar.multiselect(
    "Select Category",
    sorted(df["Category"].dropna().unique()),
    default=sorted(df["Category"].dropna().unique())
)

minimum = df["Order_Date"].min().date()
maximum = df["Order_Date"].max().date()

dates = st.sidebar.date_input(
    "Reporting Period",
    value=(minimum, maximum),
    min_value=minimum,
    max_value=maximum
)

if not regions or not categories:
    st.warning("Select at least one region and category.")
    st.stop()

if not isinstance(dates, (tuple, list)) or len(dates) != 2:
    st.info("Select both start and end dates.")
    st.stop()

start, end = dates

if start > end:
    st.error("Invalid date range.")
    st.stop()


# =====================================
# FILTER DATA
# =====================================

data = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories)) &
    (df["Order_Date"].dt.date >= start) &
    (df["Order_Date"].dt.date <= end)
].copy()

if data.empty:
    st.warning("No records found.")
    st.stop()


# =====================================
# BUSINESS CALCULATIONS
# =====================================

sales = data["Sales"].sum()
profit = data["Profit"].sum()
orders = data["Order_ID"].nunique()
quantity = data["Quantity"].sum()

average = sales / orders if orders else 0

margin = profit / sales * 100 if sales else 0


# PRODUCT ANALYSIS
products = (
    data.groupby("Product")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Quantity=("Quantity", "sum")
    )
    .reset_index()
)


# CATEGORY ANALYSIS
categories_data = (
    data.groupby("Category")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum")
    )
    .reset_index()
)


# REGIONAL ANALYSIS
regions_data = (
    data.groupby("Region")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Orders=("Order_ID", "nunique")
    )
    .reset_index()
)


# BEST PERFORMERS
best_product = products.loc[
    products["Sales"].idxmax()
]

best_category = categories_data.loc[
    categories_data["Sales"].idxmax()
]

best_region = regions_data.loc[
    regions_data["Sales"].idxmax()
]


# =====================================
# MAIN HEADER
# =====================================

st.title("Sales Intelligence Dashboard")

st.caption(
    f"Business Performance | "
    f"{start.strftime('%d %b %Y')} — "
    f"{end.strftime('%d %b %Y')}"
)

st.divider()

# =====================================
# PAGE 1: EXECUTIVE SUMMARY
# =====================================

if page == "Executive Summary":

    st.subheader("Executive Summary")

    st.write(
        "A complete overview of revenue, profitability, "
        "orders and business performance."
    )

    # KPI METRICS
    cols = st.columns(4)

    values = [
        ("Total Revenue", money(sales)),
        ("Total Profit", money(profit)),
        ("Total Orders", f"{orders:,}"),
        ("Profit Margin", f"{margin:.2f}%")
    ]

    for col, (name, value) in zip(cols, values):
        with col:
            metric(name, value)

    st.write("")

    # MONTHLY REVENUE AND PROFIT
    st.subheader("Revenue and Profit Trends")

    monthly = (
        data.set_index("Order_Date")
        .resample("MS")[["Sales", "Profit"]]
        .sum()
        .reset_index()
    )

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=monthly["Order_Date"],
        y=monthly["Sales"],
        name="Revenue",
        mode="lines+markers",
        line=dict(
            color="#4776E6",
            width=3
        ),
        fill="tozeroy",
        fillcolor="rgba(71,118,230,0.10)"
    ))

    fig.add_trace(go.Scatter(
        x=monthly["Order_Date"],
        y=monthly["Profit"],
        name="Profit",
        mode="lines+markers",
        line=dict(
            color="#12B886",
            width=3
        )
    ))

    fig.update_layout(
        title="Monthly Revenue and Profit",
        hovermode="x unified"
    )

    chart(fig)

    # CATEGORY AND REGION CHARTS
    col1, col2 = st.columns(2)

    with col1:

        fig = px.pie(
            categories_data,
            names="Category",
            values="Sales",
            hole=0.62,
            title="Sales Distribution by Category",
            color_discrete_sequence=COLORS
        )

        fig.update_traces(
            textinfo="percent+label",
            textposition="outside"
        )

        chart(fig)

    with col2:

        fig = px.bar(
            regions_data.sort_values("Sales"),
            x="Sales",
            y="Region",
            orientation="h",
            title="Regional Revenue Performance",
            color="Region",
            color_discrete_sequence=COLORS,
            text_auto=".2s"
        )

        fig.update_layout(
            showlegend=False
        )

        chart(fig)

    # BUSINESS INSIGHTS
    st.subheader("Business Insights")

    insight(
        f"🏆 Highest revenue product: "
        f"<b>{best_product['Product']}</b> — "
        f"{money(best_product['Sales'])}"
    )

    insight(
        f"📈 Leading category: "
        f"<b>{best_category['Category']}</b> — "
        f"{money(best_category['Sales'])}"
    )

    insight(
        f"🌍 Best performing region: "
        f"<b>{best_region['Region']}</b> — "
        f"{money(best_region['Sales'])}"
    )

    # =====================================
# PAGE 2: OVERVIEW
# =====================================

elif page == "Overview":

    st.subheader("Business Overview")

    # SIX KPI METRICS
    cols = st.columns(3)

    values = [
        ("Revenue", money(sales)),
        ("Profit", money(profit)),
        ("Orders", f"{orders:,}"),
        ("Units Sold", f"{quantity:,}"),
        ("Average Order Value", money(average)),
        ("Profit Margin", f"{margin:.2f}%")
    ]

    for i, (name, value) in enumerate(values):
        with cols[i % 3]:
            metric(name, value)

    st.write("")

    # MONTHLY REVENUE GRAPH
    monthly = (
        data.set_index("Order_Date")
        .resample("MS")["Sales"]
        .sum()
        .reset_index()
    )

    fig = px.area(
        monthly,
        x="Order_Date",
        y="Sales",
        markers=True,
        title="Monthly Revenue Trend",
        color_discrete_sequence=["#4776E6"]
    )

    fig.update_traces(
        line=dict(width=3),
        fillcolor="rgba(71,118,230,0.16)"
    )

    chart(fig)

    # CATEGORY AND REGION CHARTS
    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            categories_data,
            x="Category",
            y="Sales",
            color="Category",
            title="Category Performance",
            color_discrete_sequence=COLORS,
            text_auto=".2s"
        )

        chart(fig)

    with col2:

        fig = px.pie(
            regions_data,
            names="Region",
            values="Sales",
            hole=0.6,
            title="Regional Distribution",
            color_discrete_sequence=COLORS
        )

        chart(fig)


# =====================================
# PAGE 3: SALES ANALYSIS
# =====================================

elif page == "Sales Analysis":

    st.subheader("Sales Performance Analysis")

    # SALES METRICS
    c1, c2, c3 = st.columns(3)

    with c1:
        metric("Total Revenue", money(sales))

    with c2:
        metric("Total Orders", f"{orders:,}")

    with c3:
        metric("Average Order Value", money(average))

    # MONTHLY SALES GRAPH
    monthly = (
        data.set_index("Order_Date")
        .resample("MS")["Sales"]
        .sum()
        .reset_index()
    )

    fig = px.area(
        monthly,
        x="Order_Date",
        y="Sales",
        markers=True,
        title="Monthly Sales Trend",
        color_discrete_sequence=["#7950F2"]
    )

    fig.update_traces(
        line=dict(width=3),
        fillcolor="rgba(121,80,242,0.15)"
    )

    chart(fig)

    # DAILY SALES GRAPH
    daily = (
        data.set_index("Order_Date")
        .resample("D")["Sales"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        daily,
        x="Order_Date",
        y="Sales",
        markers=True,
        title="Daily Sales Performance",
        color_discrete_sequence=["#F06595"]
    )

    fig.update_traces(
        line=dict(width=2.5)
    )

    chart(fig)

    # CATEGORY SALES GRAPH
    fig = px.bar(
        categories_data,
        x="Category",
        y="Sales",
        color="Category",
        title="Sales by Category",
        color_discrete_sequence=COLORS,
        text_auto=".2s"
    )

    chart(fig)

    # =====================================
# PAGE 4: PRODUCT ANALYSIS
# =====================================

elif page == "Product Analysis":

    st.subheader("Product Performance")

    # BEST SELLING PRODUCT
    metric(
        "Best Selling Product",
        best_product["Product"]
    )

    st.caption(
        f"Revenue: {money(best_product['Sales'])}"
    )

    st.write("")

    # TOP 10 PRODUCTS BY REVENUE
    top = (
        products.nlargest(10, "Sales")
        .sort_values("Sales")
    )

    fig = px.bar(
        top,
        x="Sales",
        y="Product",
        orientation="h",
        title="Top 10 Products by Revenue",
        color="Sales",
        color_continuous_scale="Blues",
        text_auto=".2s"
    )

    chart(fig)

    # TOP 10 PRODUCTS BY PROFIT
    profitable = products.nlargest(10, "Profit")

    fig = px.bar(
        profitable,
        x="Product",
        y="Profit",
        title="Top 10 Products by Profit",
        color="Profit",
        color_continuous_scale="Teal",
        text_auto=".2s"
    )

    chart(fig)

    # PRODUCT SALES VS PROFIT
    fig = px.scatter(
        products,
        x="Sales",
        y="Profit",
        size="Quantity",
        color="Product",
        title="Product Sales vs Profit",
        color_discrete_sequence=COLORS
    )

    chart(fig)

    # PRODUCT DATA TABLE
    st.subheader("Product Performance Table")

    st.dataframe(
        products.sort_values(
            "Sales",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )

    # =====================================
# PAGE 5: REGIONAL ANALYSIS
# =====================================

elif page == "Regional Analysis":

    st.subheader("Regional Performance")

    # BEST REGION
    metric(
        "Best Performing Region",
        best_region["Region"]
    )

    st.caption(
        f"Revenue: {money(best_region['Sales'])}"
    )

    st.write("")

    # REVENUE VS PROFIT
    fig = px.bar(
        regions_data,
        x="Region",
        y=["Sales", "Profit"],
        barmode="group",
        title="Revenue vs Profit by Region",
        color_discrete_sequence=[
            "#4776E6",
            "#12B886"
        ]
    )

    chart(fig)

    # REGIONAL REVENUE SHARE
    fig = px.pie(
        regions_data,
        names="Region",
        values="Sales",
        hole=0.6,
        title="Regional Revenue Share",
        color_discrete_sequence=COLORS
    )

    fig.update_traces(
        textinfo="percent+label",
        textposition="outside"
    )

    chart(fig)

    # ORDERS BY REGION
    fig = px.bar(
        regions_data,
        x="Region",
        y="Orders",
        title="Orders by Region",
        color="Orders",
        color_continuous_scale="Purples",
        text_auto=True
    )

    chart(fig)

    # REGIONAL TABLE
    st.subheader("Regional Performance Table")

    st.dataframe(
        regions_data.sort_values(
            "Sales",
            ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )


# =====================================
# PAGE 6: PROFIT ANALYSIS
# =====================================

elif page == "Profit Analysis":

    st.subheader("Profitability Analysis")

    # PROFIT METRICS
    c1, c2, c3 = st.columns(3)

    with c1:
        metric("Total Profit", money(profit))

    with c2:
        metric("Profit Margin", f"{margin:.2f}%")

    with c3:
        metric("Total Revenue", money(sales))

    # CATEGORY REVENUE VS PROFIT
    fig = px.bar(
        categories_data,
        x="Category",
        y=["Sales", "Profit"],
        barmode="group",
        title="Revenue vs Profit by Category",
        color_discrete_sequence=[
            "#4776E6",
            "#12B886"
        ]
    )

    chart(fig)

    # SALES AND PROFIT RELATIONSHIP
    fig = px.scatter(
        data,
        x="Sales",
        y="Profit",
        color="Category",
        size="Quantity",
        hover_data=["Product", "Region"],
        title="Sales and Profit Relationship",
        color_discrete_sequence=COLORS
    )

    chart(fig)

    # PROFIT BY REGION
    fig = px.bar(
        regions_data,
        x="Region",
        y="Profit",
        title="Profit by Region",
        color="Profit",
        color_continuous_scale="Greens",
        text_auto=".2s"
    )

    chart(fig)

    # PROFIT CONTRIBUTION
    fig = px.pie(
        categories_data,
        names="Category",
        values="Profit",
        hole=0.6,
        title="Profit Contribution by Category",
        color_discrete_sequence=COLORS
    )

    chart(fig)

    # =====================================
# PAGE 7: DATA EXPLORER
# =====================================

elif page == "Data Explorer":

    st.subheader("Explore Your Dataset")

    st.write(
        "Search, view and download your business data."
    )

    # SEARCH
    search = st.text_input(
        "Search Product, Region or Order ID",
        placeholder="Enter search keyword..."
    )

    result = data.copy()

    if search:

        mask = (
            result["Product"].astype(str).str.contains(
                search,
                case=False,
                na=False
            )
            |
            result["Region"].astype(str).str.contains(
                search,
                case=False,
                na=False
            )
            |
            result["Order_ID"].astype(str).str.contains(
                search,
                case=False,
                na=False
            )
        )

        result = result[mask]

    # RECORD COUNT
    st.metric(
        "Records Found",
        f"{len(result):,}"
    )

    # DATA TABLE
    st.subheader("Sales Records")

    st.dataframe(
        result,
        use_container_width=True,
        hide_index=True
    )

    # DOWNLOAD CSV
    csv = result.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Filtered CSV",
        data=csv,
        file_name="Sales_Report.csv",
        mime="text/csv"
    )


# =====================================
# FINAL FOOTER
# =====================================

st.divider()

st.caption(
    "Sales Intelligence Dashboard | Business Performance Analytics"
)

st.caption(
    "Powered by Python, Pandas, Streamlit and Plotly"
)