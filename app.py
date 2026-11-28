
import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Bank Churn Analytics",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. CUSTOM UI DESIGN
# =====================================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #080F1D, #101D32);
    color: #F1F5F9;
    font-family: 'Segoe UI', sans-serif;
}

header[data-testid="stHeader"] {
    background: #080F1D !important;
    border-bottom: 1px solid #1E3552;
}

[data-testid="stToolbar"],
[data-testid="stDecoration"] {
    background: transparent !important;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #14243B, #0C1729);
    border-right: 1px solid #29415F;
}

section[data-testid="stSidebar"] * {
    color: #EAF2FF !important;
}

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2 {
    color: #67D5FF !important;
    font-weight: 800;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label {
    background: rgba(255,255,255,0.05);
    padding: 10px;
    border-radius: 9px;
    margin-bottom: 7px;
    border: 1px solid transparent;
    transition: 0.2s ease;
}

section[data-testid="stSidebar"] div[data-testid="stRadio"] label:hover {
    background: rgba(56,189,248,0.15);
    border-color: #38BDF8;
}

h1, h2, h3 {
    color: #F1F5F9 !important;
    font-weight: 800 !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #192D48, #122139);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #294767;
    box-shadow: 0 5px 18px rgba(0,0,0,0.2);
    transition: 0.25s ease;
}

[data-testid="stMetric"]:hover {
    border-color: #38BDF8;
    transform: translateY(-3px);
}

[data-testid="stMetricLabel"] {
    color: #B8CBE2 !important;
}

[data-testid="stMetricValue"] {
    color: #38BDF8 !important;
    font-weight: 800;
}

[data-testid="stDataFrame"] {
    border: 1px solid #29415F;
    border-radius: 12px;
}

[data-testid="stAlert"] {
    background: #172B45;
    border: 1px solid #38BDF8;
    border-radius: 10px;
}

.stCaption {
    color: #A9BCD2 !important;
}

hr {
    border-color: #29415F;
}

.stButton button,
.stDownloadButton button {
    background: linear-gradient(90deg, #0284C7, #2563EB);
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. LOAD DATA
# =====================================================

@st.cache_data
def load_data():
    data = pd.read_csv("data/BankChurn.csv")

    required_columns = [
        "CustomerId", "Geography", "Gender", "Age",
        "Tenure", "Balance", "NumOfProducts",
        "HasCrCard", "IsActiveMember",
        "EstimatedSalary", "CreditScore", "Exited"
    ]

    missing = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing:
        raise ValueError(
            f"Required columns missing from dataset: {missing}"
        )

    return data


try:
    df = load_data()
except Exception as error:
    st.error(f"Dataset loading error: {error}")
    st.stop()


# =====================================================
# 4. COMMON CHART DESIGN
# =====================================================

def style_chart(fig, height=400):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#F1F5F9", size=12),
        height=height,
        margin=dict(t=35, b=35, l=25, r=25),
        legend_title_text=""
    )

    fig.update_xaxes(
        showgrid=False,
        zeroline=False
    )

    fig.update_yaxes(
        gridcolor="#29415F",
        zeroline=False
    )

    return fig


def show_metrics(items):
    cols = st.columns(len(items))

    for col, (label, value) in zip(cols, items):
        col.metric(label, value)


def churn_rate(data):
    if len(data) == 0:
        return 0
    return data["Exited"].mean() * 100


# =====================================================
# 5. SIDEBAR NAVIGATION
# =====================================================

st.sidebar.title("🏦 BANK ANALYTICS")
st.sidebar.caption("Customer Intelligence Platform")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Geography",
        "Age",
        "Tenure",
        "Financial",
        "High-Value Customers",
        "Customer Explorer"
    ]
)

st.sidebar.divider()
st.sidebar.caption("European Banking Dataset")
st.sidebar.caption(f"Total Records: {len(df):,}")


# =====================================================
# 6. MAIN HEADER
# =====================================================

st.title("🏦 Bank Customer Churn Analytics")

st.markdown(
    "### Customer Segmentation & Churn Pattern Analytics"
)

st.caption(
    "European Banking Dataset | Customer Intelligence Dashboard"
)

st.divider()


# =====================================================
# 7. OVERVIEW
# =====================================================

if page == "Overview":

    total = len(df)
    churned = int(df["Exited"].sum())
    retained = total - churned
    overall_rate = churn_rate(df)

    inactive = df[df["IsActiveMember"] == 0]
    active = df[df["IsActiveMember"] == 1]

    engagement_gap = (
        churn_rate(inactive) - churn_rate(active)
    )

    st.subheader("Banking Performance Overview")

    show_metrics([
        ("Total Customers", f"{total:,}"),
        ("Retained Customers", f"{retained:,}"),
        ("Churned Customers", f"{churned:,}"),
        ("Overall Churn Rate", f"{overall_rate:.2f}%")
    ])

    st.divider()

    st.subheader("Customer Intelligence Indicators")

    show_metrics([
        ("Engagement Drop Indicator", f"{engagement_gap:.2f} pp"),
        ("Inactive Customer Churn", f"{churn_rate(inactive):.2f}%"),
        ("Active Customer Churn", f"{churn_rate(active):.2f}%")
    ])

    st.caption(
        "Engagement Drop Indicator = inactive customer churn rate "
        "minus active customer churn rate, measured in percentage points."
    )

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Customer Retention Distribution")

        status = pd.DataFrame({
            "Status": ["Retained", "Churned"],
            "Customers": [retained, churned]
        })

        fig = px.pie(
            status,
            names="Status",
            values="Customers",
            hole=0.65,
            color="Status",
            color_discrete_map={
                "Retained": "#38BDF8",
                "Churned": "#F97373"
            }
        )

        fig.update_traces(
            textinfo="percent+label",
            textfont_size=13
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with right:
        st.subheader("Geography-wise Customers")

        geo = df.groupby("Geography").size().reset_index(
            name="Customers"
        )

        fig = px.bar(
            geo,
            x="Geography",
            y="Customers",
            color="Geography",
            text="Customers",
            color_discrete_sequence=[
                "#38BDF8", "#818CF8", "#2DD4BF"
            ]
        )

        fig.update_traces(textposition="outside")

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.divider()

    st.subheader("Recent Customer Records")

    st.dataframe(
        df.head(10),
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# 8. GEOGRAPHY ANALYSIS
# =====================================================

elif page == "Geography":

    st.title("🌍 Geography Analysis")
    st.caption("Country-wise customer segmentation and churn performance")

    geo = df.groupby("Geography").agg(
        Total_Customers=("CustomerId", "count"),
        Churned_Customers=("Exited", "sum"),
        Average_Balance=("Balance", "mean")
    ).reset_index()

    geo["Retained_Customers"] = (
        geo["Total_Customers"] - geo["Churned_Customers"]
    )

    geo["Churn_Rate"] = (
        geo["Churned_Customers"] /
        geo["Total_Customers"] * 100
    ).round(2)

    overall_rate = churn_rate(df)

    geo["Risk_Index"] = (
        geo["Churn_Rate"] / overall_rate * 100
    ).round(2)

    highest_risk = geo.loc[geo["Churn_Rate"].idxmax()]

    show_metrics([
        ("Countries", str(geo["Geography"].nunique())),
        ("Highest Churn Country", highest_risk["Geography"]),
        ("Highest Churn Rate", f"{highest_risk['Churn_Rate']:.2f}%")
    ])

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Country-wise Churn Rate")

        fig = px.bar(
            geo,
            x="Geography",
            y="Churn_Rate",
            color="Churn_Rate",
            text="Churn_Rate",
            color_continuous_scale=["#38BDF8", "#F97373"],
            labels={
                "Geography": "Country",
                "Churn_Rate": "Churn Rate (%)"
            }
        )

        fig.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside"
        )

        fig.update_layout(coloraxis_showscale=False)

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with right:
        st.subheader("Customer Distribution")

        fig = px.pie(
            geo,
            names="Geography",
            values="Total_Customers",
            hole=0.60,
            color_discrete_sequence=[
                "#38BDF8", "#818CF8", "#2DD4BF"
            ]
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.divider()

    st.subheader("Retained vs Churned Customers")

    comparison = geo.melt(
        id_vars="Geography",
        value_vars=[
            "Retained_Customers",
            "Churned_Customers"
        ],
        var_name="Customer_Status",
        value_name="Customers"
    )

    fig = px.bar(
        comparison,
        x="Geography",
        y="Customers",
        color="Customer_Status",
        barmode="group",
        color_discrete_map={
            "Retained_Customers": "#38BDF8",
            "Churned_Customers": "#F97373"
        }
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

    st.divider()

    st.subheader("Geographic Risk Analysis")

    st.caption(
        "Risk Index = Country churn rate / Overall churn rate × 100. "
        "Above 100 means above-average churn."
    )

    st.dataframe(
        geo.style.format({
            "Churn_Rate": "{:.2f}%",
            "Average_Balance": "{:,.2f}",
            "Risk_Index": "{:.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )

    st.info(
        f"{highest_risk['Geography']} has the highest observed "
        f"churn rate at {highest_risk['Churn_Rate']:.2f}%."
    )


# =====================================================
# 9. AGE ANALYSIS
# =====================================================

elif page == "Age":

    st.title("👥 Age-wise Customer Analysis")
    st.caption("Understand churn behaviour across customer age groups")

    df["Age_Group"] = pd.cut(
        df["Age"],
        bins=[0, 25, 35, 45, 55, float("inf")],
        labels=["18-25", "26-35", "36-45", "46-55", "56+"]
    )

    age_data = df.groupby(
        "Age_Group", observed=False
    ).agg(
        Total_Customers=("CustomerId", "count"),
        Churned_Customers=("Exited", "sum"),
        Average_Balance=("Balance", "mean")
    ).reset_index()

    age_data["Churn_Rate"] = (
        age_data["Churned_Customers"] /
        age_data["Total_Customers"].replace(0, pd.NA) * 100
    ).fillna(0).round(2)

    highest = age_data.loc[age_data["Churn_Rate"].idxmax()]

    show_metrics([
        ("Age Groups", str(len(age_data))),
        ("Highest Churn Group", str(highest["Age_Group"])),
        ("Highest Churn Rate", f"{highest['Churn_Rate']:.2f}%")
    ])

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Age Group Customer Distribution")

        fig = px.bar(
            age_data,
            x="Age_Group",
            y="Total_Customers",
            text="Total_Customers",
            color="Total_Customers",
            color_continuous_scale=["#2DD4BF", "#38BDF8"]
        )

        fig.update_layout(coloraxis_showscale=False)

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with right:
        st.subheader("Age Group Churn Rate")

        fig = px.bar(
            age_data,
            x="Age_Group",
            y="Churn_Rate",
            text="Churn_Rate",
            color="Churn_Rate",
            color_continuous_scale=["#38BDF8", "#F97373"]
        )

        fig.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside"
        )

        fig.update_layout(coloraxis_showscale=False)

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.divider()

    st.subheader("Age Group Analysis Table")

    st.dataframe(
        age_data.style.format({
            "Churn_Rate": "{:.2f}%",
            "Average_Balance": "{:,.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )

    st.info(
        f"Age group {highest['Age_Group']} has the highest "
        f"observed churn rate ({highest['Churn_Rate']:.2f}%)."
    )


# =====================================================
# 10. TENURE ANALYSIS
# =====================================================

elif page == "Tenure":

    st.title("📅 Tenure Analysis")
    st.caption("Explore the relationship between customer loyalty and churn")

    tenure_data = df.groupby("Tenure").agg(
        Total_Customers=("CustomerId", "count"),
        Churned_Customers=("Exited", "sum"),
        Average_Balance=("Balance", "mean")
    ).reset_index()

    tenure_data["Churn_Rate"] = (
        tenure_data["Churned_Customers"] /
        tenure_data["Total_Customers"] * 100
    ).round(2)

    highest = tenure_data.loc[
        tenure_data["Churn_Rate"].idxmax()
    ]

    lowest = tenure_data.loc[
        tenure_data["Churn_Rate"].idxmin()
    ]

    show_metrics([
        ("Tenure Periods", str(len(tenure_data))),
        ("Highest Churn Tenure", f"{highest['Tenure']} years"),
        ("Lowest Churn Rate", f"{lowest['Churn_Rate']:.2f}%")
    ])

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Customer Distribution by Tenure")

        fig = px.bar(
            tenure_data,
            x="Tenure",
            y="Total_Customers",
            text="Total_Customers",
            color="Total_Customers",
            color_continuous_scale=["#2DD4BF", "#38BDF8"]
        )

        fig.update_layout(coloraxis_showscale=False)

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with right:
        st.subheader("Tenure-wise Churn Trend")

        fig = px.line(
            tenure_data,
            x="Tenure",
            y="Churn_Rate",
            markers=True,
            text="Churn_Rate",
            color_discrete_sequence=["#38BDF8"]
        )

        fig.update_traces(
            line=dict(width=3),
            textposition="top center"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.divider()

    st.subheader("Tenure Performance Table")

    st.dataframe(
        tenure_data.style.format({
            "Churn_Rate": "{:.2f}%",
            "Average_Balance": "{:,.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# 11. FINANCIAL ANALYSIS
# =====================================================

elif page == "Financial":

    st.title("💰 Financial Analysis")
    st.caption("Compare financial characteristics of retained and churned customers")

    financial = df.groupby("Exited").agg(
        Total_Customers=("CustomerId", "count"),
        Average_Balance=("Balance", "mean"),
        Average_Salary=("EstimatedSalary", "mean"),
        Average_Credit_Score=("CreditScore", "mean")
    ).reset_index()

    financial["Customer_Status"] = financial["Exited"].map({
        0: "Retained",
        1: "Churned"
    })

    retained_data = df[df["Exited"] == 0]
    churned_data = df[df["Exited"] == 1]

    show_metrics([
        ("Retained Avg. Balance", f"{retained_data['Balance'].mean():,.0f}"),
        ("Churned Avg. Balance", f"{churned_data['Balance'].mean():,.0f}"),
        ("Retained Avg. Salary", f"{retained_data['EstimatedSalary'].mean():,.0f}"),
        ("Churned Avg. Salary", f"{churned_data['EstimatedSalary'].mean():,.0f}")
    ])

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Average Balance Comparison")

        fig = px.bar(
            financial,
            x="Customer_Status",
            y="Average_Balance",
            color="Customer_Status",
            text="Average_Balance",
            color_discrete_map={
                "Retained": "#38BDF8",
                "Churned": "#F97373"
            }
        )

        fig.update_traces(
            texttemplate="%{text:,.0f}",
            textposition="outside"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with right:
        st.subheader("Average Salary Comparison")

        fig = px.bar(
            financial,
            x="Customer_Status",
            y="Average_Salary",
            color="Customer_Status",
            text="Average_Salary",
            color_discrete_map={
                "Retained": "#38BDF8",
                "Churned": "#F97373"
            }
        )

        fig.update_traces(
            texttemplate="%{text:,.0f}",
            textposition="outside"
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.divider()

    st.subheader("Credit Score Comparison")

    fig = px.bar(
        financial,
        x="Customer_Status",
        y="Average_Credit_Score",
        color="Customer_Status",
        text="Average_Credit_Score",
        color_discrete_map={
            "Retained": "#38BDF8",
            "Churned": "#F97373"
        }
    )

    fig.update_traces(
        texttemplate="%{text:.2f}",
        textposition="outside"
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True
    )

    st.subheader("Detailed Financial Comparison")

    st.dataframe(
        financial[
            [
                "Customer_Status",
                "Total_Customers",
                "Average_Balance",
                "Average_Salary",
                "Average_Credit_Score"
            ]
        ].style.format({
            "Average_Balance": "{:,.2f}",
            "Average_Salary": "{:,.2f}",
            "Average_Credit_Score": "{:.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# 12. HIGH-VALUE CUSTOMER ANALYSIS
# =====================================================

elif page == "High-Value Customers":

    st.title("💎 High-Value Customer Analysis")

    st.caption(
        "Identify customers with higher account balances "
        "and understand their churn behaviour."
    )

    # Top 25% balance customers
    threshold = df["Balance"].quantile(0.75)

    high_value = df[df["Balance"] >= threshold].copy()

    high_churned = high_value[
        high_value["Exited"] == 1
    ]

    high_rate = churn_rate(high_value)

    show_metrics([
        ("High-Value Threshold", f"{threshold:,.2f}"),
        ("High-Value Customers", f"{len(high_value):,}"),
        ("High-Value Churned", f"{len(high_churned):,}"),
        ("High-Value Churn Rate", f"{high_rate:.2f}%")
    ])

    st.caption(
        "High-value customers are defined here as customers "
        "whose balance is at or above the dataset's 75th percentile."
    )

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("High-Value Customer Status")

        status = pd.DataFrame({
            "Status": ["Retained", "Churned"],
            "Customers": [
                int((high_value["Exited"] == 0).sum()),
                int((high_value["Exited"] == 1).sum())
            ]
        })

        fig = px.pie(
            status,
            names="Status",
            values="Customers",
            hole=0.60,
            color="Status",
            color_discrete_map={
                "Retained": "#38BDF8",
                "Churned": "#F97373"
            }
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    with right:
        st.subheader("High-Value Churn by Country")

        country = high_value.groupby("Geography").agg(
            Total_Customers=("CustomerId", "count"),
            Churned_Customers=("Exited", "sum")
        ).reset_index()

        country["Churn_Rate"] = (
            country["Churned_Customers"] /
            country["Total_Customers"] * 100
        ).round(2)

        fig = px.bar(
            country,
            x="Geography",
            y="Churn_Rate",
            color="Churn_Rate",
            text="Churn_Rate",
            color_continuous_scale=["#38BDF8", "#F97373"]
        )

        fig.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside"
        )

        fig.update_layout(coloraxis_showscale=False)

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True
        )

    st.divider()

    st.subheader("High-Value Customer Records")

    st.dataframe(
        high_value[
            [
                "CustomerId",
                "Geography",
                "Age",
                "Balance",
                "CreditScore",
                "IsActiveMember",
                "Exited"
            ]
        ].sort_values(
            "Balance",
            ascending=False
        ).head(100),
        use_container_width=True,
        hide_index=True
    )

    st.info(
        f"{len(high_churned):,} high-value customers have churned. "
        f"Their churn rate is {high_rate:.2f}%."
    )


# =====================================================
# 13. CUSTOMER EXPLORER
# =====================================================

elif page == "Customer Explorer":

    st.title("🔎 Customer Explorer")

    st.caption(
        "Search, filter and explore individual customer records."
    )

    st.subheader("Customer Filters")

    col1, col2 = st.columns(2)

    with col1:
        countries = st.multiselect(
            "Select Geography",
            options=sorted(df["Geography"].dropna().unique()),
            default=sorted(df["Geography"].dropna().unique())
        )

        genders = st.multiselect(
            "Select Gender",
            options=sorted(df["Gender"].dropna().unique()),
            default=sorted(df["Gender"].dropna().unique())
        )

        statuses = st.multiselect(
            "Customer Status",
            options=["Retained", "Churned"],
            default=["Retained", "Churned"]
        )

    with col2:
        min_age = int(df["Age"].min())
        max_age = int(df["Age"].max())

        age_range = st.slider(
            "Age Range",
            min_value=min_age,
            max_value=max_age,
            value=(min_age, max_age)
        )

        min_balance = float(df["Balance"].min())
        max_balance = float(df["Balance"].max())

        balance_range = st.slider(
            "Balance Range",
            min_value=min_balance,
            max_value=max_balance,
            value=(min_balance, max_balance),
            format="%.0f"
        )

    # APPLY FILTERS
    filtered = df[
        df["Geography"].isin(countries)
        & df["Gender"].isin(genders)
        & df["Age"].between(age_range[0], age_range[1])
        & df["Balance"].between(
            balance_range[0],
            balance_range[1]
        )
    ].copy()

    selected_status = []

    if "Retained" in statuses:
        selected_status.append(0)

    if "Churned" in statuses:
        selected_status.append(1)

    filtered = filtered[
        filtered["Exited"].isin(selected_status)
    ]

    filtered["Customer_Status"] = filtered["Exited"].map({
        0: "Retained",
        1: "Churned"
    })

    st.divider()

    st.subheader("Filtered Customer Summary")

    show_metrics([
        ("Matching Customers", f"{len(filtered):,}"),
        ("Churned Customers", f"{int(filtered['Exited'].sum()):,}"),
        ("Filtered Churn Rate", f"{churn_rate(filtered):.2f}%")
    ])

    st.divider()

    st.subheader("Customer Records")

    display_columns = [
        "CustomerId",
        "Geography",
        "Gender",
        "Age",
        "Tenure",
        "Balance",
        "CreditScore",
        "IsActiveMember",
        "Customer_Status"
    ]

    st.dataframe(
        filtered[display_columns],
        use_container_width=True,
        hide_index=True
    )

    # DOWNLOAD FILTERED DATA
    csv_data = filtered.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇ Download Filtered Customer Data",
        data=csv_data,
        file_name="filtered_bank_customers.csv",
        mime="text/csv"
    )


# =====================================================
# 14. FOOTER
# =====================================================

st.divider()

st.caption(
    "Bank Customer Churn Analytics | Customer Segmentation "
    "& Churn Pattern Analytics"
)
