
import streamlit as st
import plotly.express as px
st.set_page_config(
    page_title="Zippto Night Owl",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Owl")
st.subheader("Business Analytics Dashboard")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a section",
    [
        "Overview",
        "Profitability Analysis",
        "Customer Analysis",
        "A/B Testing",
        "Business Insights",
        "Recommendations"
    ]
)

st.header(page)

st.success("Dashboard successfully loaded!")
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"

overall_kpi = pd.read_csv(DATA_DIR / "overall_kpi_df.csv")

if page == "Overview":

    st.subheader("Key Performance Indicators")

    kpi = overall_kpi.set_index("Business KPI")["Value"]

    col1, col2 = st.columns(2)
    col3, col4 = st.columns(2)

    col1.metric("Total Orders",
                f"{kpi['Total Orders']:,.0f}")

    col2.metric("Delivered Orders",
                f"{kpi['Delivered Orders']:,.0f}")

    col3.metric("Delivery Success Rate",
                f"{kpi['Delivery Success Rate (%)']:.2f}%")

    col4.metric("On-Time Delivery Rate",
                f"{kpi['On-Time Delivery Rate (%)']:.2f}%")

    st.subheader("Overall Business Performance")

    st.dataframe(overall_kpi,
                 use_container_width=True,
                 hide_index=True)
    st.divider()

    st.subheader("Order Status Distribution")

    import plotly.express as px

    order_status = pd.DataFrame({
        "Status": ["Delivered", "Cancelled", "Refunded"],
        "Orders": [
            kpi["Delivered Orders"],
            kpi["Cancelled Orders"],
            kpi["Refunded Orders"]
        ]
    })

    fig = px.pie(
        order_status,
        names="Status",
        values="Orders",
        hole=0.5,
        color="Status",
        color_discrete_map={
            "Delivered": "#22a06b",
            "Cancelled": "#e5a43b",
            "Refunded": "#e05252"
        }
    )

    st.plotly_chart(fig, use_container_width=True)
    st.divider()

    st.subheader("Hourly Order Demand Analysis")

    hourly = pd.read_csv(DATA_DIR / "hourly_summary.csv")

    st.dataframe(hourly, use_container_width=True)

    fig_hourly = px.line(
        hourly.sort_values("order_hour"),
        x="order_hour",
        y=["total_orders", "delivered_orders"],
        markers=True,
        title="Hourly Order Demand Trend"
    )

    st.plotly_chart(fig_hourly, use_container_width=True)
elif page == "Profitability Analysis":

    st.subheader("Financial Performance")

    financial = pd.read_csv(
        DATA_DIR / "financial_summary.csv"
    )

    st.dataframe(
        financial,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Store Profitability")

    store_profit = pd.read_csv(
        DATA_DIR / "store_profitability.csv"
    )

    st.dataframe(
        store_profit,
        use_container_width=True,
        hide_index=True
    )
    st.divider()

    st.subheader("GMV by Order Status")

    import plotly.express as px

    fig_financial = px.bar(
        financial,
        x="status",
        y="total_gmv",
        color="status",
        title="GMV by Order Status",
        text_auto=".3s"
    )

    st.plotly_chart(
        fig_financial,
        use_container_width=True
    )
    st.divider()

    st.subheader("Store Profitability Analysis")

    store_profit = pd.read_csv(
        DATA_DIR / "store_profitability.csv"
    )

    store_profit["Profitability"] = (   
        store_profit["contribution_after_store_cost"]
        .apply(lambda x: "Profitable" if x > 0
               else "Loss-making" if x < 0
               else "Break-even")
    )

    fig_store = px.bar(
        store_profit.sort_values(
            "contribution_after_store_cost",
            ascending=False
        ),
        x="store_id",
        y="contribution_after_store_cost",
        color="Profitability",
        hover_data=["city", "net_revenue"],
        title="Store-wise Profitability Comparison",
        color_discrete_map={
            "Profitable": "#22a06b",
            "Loss-making": "#e05252",
            "Break-even": "#808080"
        },
        labels={
            "store_id": "Store ID",
            "contribution_after_store_cost": "Contribution After Store Cost"
        }
    )

    st.plotly_chart(
        fig_store,
        use_container_width=True
    )
    st.divider()

    st.subheader("Store Profitability Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Stores",
        store_profit["store_id"].nunique()
    )

    col2.metric(
        "Profitable Stores",
        int((store_profit["contribution_after_store_cost"] > 0).sum())
    )

    col3.metric(
        "Loss-making Stores",
        int((store_profit["contribution_after_store_cost"] < 0).sum())
    )
elif page == "Customer Analysis":

    st.header("Customer Analysis")

    st.subheader("Dataset Quality Summary")

    quality = pd.read_csv(DATA_DIR / "quality_summary.csv")

    st.dataframe(quality, use_container_width=True)

    st.divider()

    st.subheader("Customer Refund Analysis")

    refund = pd.read_csv(DATA_DIR / "refund_summary.csv")

    st.dataframe(
        refund,
        use_container_width=True,
        hide_index=True
    )

    fig_refund = px.bar(
        refund.sort_values("refund_rate", ascending=False),
        x="city",
        y="refund_rate",
        color="refund_rate",
        color_continuous_scale="Reds",
        title="City-wise Refund Rate Comparison",
        hover_data=["delivered_gmv", "refund_amount"],
        labels={
            "city": "City",
            "refund_rate": "Refund Rate (%)"
        }
    )

    st.plotly_chart(
        fig_refund,
        use_container_width=True
    )
    st.divider()

    st.subheader("Customer Refund Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Refund Amount",
        f"₹{refund['refund_amount'].sum():,.2f}"
    )

    col2.metric(
        "Overall Refund Rate",
        f"{refund['refund_amount'].sum() / refund['delivered_gmv'].sum() * 100:.2f}%"
    )

    col3.metric(
        "Highest Refund Rate City",
        refund.loc[refund["refund_rate"].idxmax(), "city"]
    )
    
elif page == "A/B Testing":

    st.header("A/B Testing Analysis")

    st.subheader("Free Delivery Experiment")

    ab = pd.read_csv(
        DATA_DIR / "ab_experiment_summary.csv"
    )

    st.dataframe(
        ab,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("A/B Experiment Results")

    control = ab.loc[
        ab["experiment_group"] == "control"
    ].iloc[0]

    treatment = ab.loc[
        ab["experiment_group"] == "free_delivery"
    ].iloc[0]

    control_rate = control["orders_per_customer"]
    treatment_rate = treatment["orders_per_customer"]

    lift = (
        (treatment_rate - control_rate)
        / control_rate
    ) * 100

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Control Orders per Customer",
        f"{control_rate:.4f}"
    )

    col2.metric(
        "Free Delivery Orders per Customer",
        f"{treatment_rate:.4f}"
    )

    col3.metric(
        "Relative Experiment Lift",
        f"{lift:.2f}%"
    )

    st.divider()

    fig_ab = px.bar(
        ab,
        x="experiment_group",
        y="orders_per_customer",
        color="experiment_group",
        title="Orders per Customer by Experiment Group",
        labels={
            "experiment_group": "Experiment Group",
            "orders_per_customer": "Orders per Customer"
        }
    )

    st.plotly_chart(fig_ab, use_container_width=True)
    
    st.warning(
        "Statistical significance and incremental "
        "profitability should be evaluated before "
        "expanding the free delivery offer."
    )
elif page == "Business Insights":

    st.header("Key Business Insights")

    ab = pd.read_csv(
        DATA_DIR / "ab_experiment_summary.csv"
    )

    refund = pd.read_csv(
        DATA_DIR / "refund_summary.csv"
    )

    control = ab.loc[
        ab["experiment_group"] == "control",
        "orders_per_customer"
    ].iloc[0]

    treatment = ab.loc[
        ab["experiment_group"] == "free_delivery",
        "orders_per_customer"
    ].iloc[0]

    lift = (treatment - control) / control * 100

    refund_rate = (
        refund["refund_amount"].sum() /
        refund["delivered_gmv"].sum() * 100
    )

    highest_refund_city = refund.loc[
        refund["refund_rate"].idxmax(), "city"
    ]

    col1, col2, col3 = st.columns(3)

    col1.metric("Experiment Lift", f"{lift:.2f}%")
    col2.metric("Refund Rate", f"{refund_rate:.2f}%")
    col3.metric("Refund Risk City", highest_refund_city)

    st.divider()

    st.subheader("1. Free Delivery Impact")

    st.success(
        f"The free delivery group recorded {lift:.2f}% "
        "higher orders per assigned customer than "
        "the control group."
    )

    st.subheader("2. Customer Refund Risk")

    st.warning(
        f"{highest_refund_city} recorded the highest "
        "refund rate among the analyzed cities."
    )

    st.subheader("3. Operational Efficiency")

    st.info(
        "Optimize rider allocation based on hourly "
        "demand and store-level performance."
    )

    st.subheader("4. Profitability Strategy")

    st.info(
         "All 16 analyzed night-operation stores are "
        "loss-making after fixed store costs. "
        "Prioritize cost optimization and pilot "
        "improvements in stores closest to break-even "
        "before expanding night-time operations."
    )

    st.subheader("5. Sustainable Growth")

    st.warning(
        "Evaluate statistical significance and "
        "incremental profitability before scaling "
        "free delivery promotions."
    )
    
elif page == "Recommendations":

    st.header("Strategic Business Recommendations")

    st.subheader("1. City-wise Expansion Strategy")

    st.info(
        "Prioritize Bengaluru and Mumbai for controlled "
        "optimization pilots, as both cities achieve positive "
        "projected contribution under the combined optimization "
        "scenario. Focus on cost reduction and demand improvement "
        "in Hyderabad and Gurugram before expansion."
    )

    st.subheader("2. Free Delivery Strategy")

    st.success(
        "The free delivery group recorded 14.85% higher "
        "orders per assigned customer. Continue targeted "
        "experiments before expanding the promotion."
    )

    st.subheader("3. Reduce Customer Refunds")

    st.warning(
        "Prioritize Bengaluru for refund investigation "
        "and improve delivery quality, order accuracy "
        "and customer satisfaction."
    )

    st.subheader("4. Operational Optimization")

    st.info(
        "Allocate delivery riders based on peak night-time "
        "demand and optimize store-level operating costs."
    )

    st.divider()

    st.subheader("5. Scenario Analysis")

    scenario = pd.read_csv(
        DATA_DIR / "final_scenario_recommendations.csv"
    )

    st.dataframe(
        scenario,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("6. Final Business Decision")

    st.success(
        "Recommended strategy: optimize existing night-time "
        "operations before expansion. Conduct controlled pilots "
        "in Bengaluru and Mumbai, reduce operating costs in "
        "Hyderabad and Gurugram, and expand only after "
        "achieving sustainable profitability."
    )

    st.warning(
        "Validate statistical significance and incremental "
        "profitability before large-scale expansion."
    )