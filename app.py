import streamlit as st
import pandas as pd
import json
from google import genai

st.set_page_config(
    page_title="Blinkit GenAI",
    layout="wide"
)

st.markdown("""
<div style="background-color:#F8CB46;
            padding:25px;
            border-radius:12px;
            margin-bottom:25px;">
    <h1 style="color:#318616; margin:0;">
        Blinkit GenAI Sales Intelligence
    </h1>
    <p style="color:#1F2937; font-size:18px;">
        AI-Powered Retail Analytics
    </p>
</div>
""", unsafe_allow_html=True)

st.caption("Independent e-commerce analytics case study")

# Load datasets
products = pd.read_csv("blinkit_products.csv")
order_items = pd.read_csv("blinkit_order_items.csv")

# Merge datasets
sales_df = pd.merge(
    order_items,
    products,
    on="product_id",
    how="left"
)

# Calculate revenue
sales_df["revenue"] = sales_df["quantity"] * sales_df["unit_price"]

# Calculate KPIs
total_revenue = sales_df["revenue"].sum()
total_orders = sales_df["order_id"].nunique()
aov = total_revenue / total_orders
col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.metric("Total Revenue", f"₹{total_revenue:,.2f}")

with col2:
    with st.container(border=True):
        st.metric("Total Orders", f"{total_orders:,}")

with col3:
    with st.container(border=True):
        st.metric("Average Order Value", f"₹{aov:,.2f}")

category_revenue = sales_df.groupby('category')['revenue'].sum().sort_values(ascending=False)
category_quantity = sales_df.groupby('category')['quantity'].sum().sort_values(ascending=False)
st.divider()

st.header("Category Performance")

chart1, chart2 = st.columns(2)

with chart1:
    st.subheader("Revenue by Category")
    st.bar_chart(category_revenue, color="#318616")

with chart2:
    st.subheader("Units Sold by Category")
    st.bar_chart(category_quantity, color="#F8CB46")

business_metrics = {
    "total_revenue": round(float(total_revenue), 2),
    "total_orders": int(total_orders),
    "average_order_value": round(float(aov), 2),
    "top_categories_by_revenue": category_revenue.head(5).round(2).to_dict(),
    "top_categories_by_quantity": category_quantity.head(5).to_dict()
}

metrics_json = json.dumps(business_metrics, indent=4)

st.divider()

st.header("AI-Powered Business Insights")

st.write(
    "Generate a management report using "
    "Generative AI and calculated sales metrics."
)

api_key = st.text_input(
    "Enter your Gemini API Key",
    type="password"
)

generate = st.button("Generate AI Report")
if "ai_report" not in st.session_state:
    st.session_state["ai_report"] = None
prompt = f"""
You are an e-commerce business analyst.

Analyse the following sales metrics from an independent
Blinkit retail case study:

{metrics_json}

Generate a professional management report containing:

1. Executive summary
2. Overall sales performance
3. Top-performing categories
4. Comparison of revenue and sales volume
5. Three actionable business recommendations

Rules:
- Use only the supplied data.
- Do not invent numbers or dates.
- Do not assume historical growth or profitability.
- Do not infer customer purchasing behaviour.
- Distinguish findings from recommendations.
- Mention limitations where relevant.
- Present monetary values in Indian Rupees.
"""
if generate:
    st.session_state["ai_report"] = None

    if not api_key:
        st.warning("Please enter your Gemini API key.")
    else:
        try:
            client = genai.Client(api_key=api_key)

            with st.spinner("Generating business report..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                st.session_state["ai_report"] = response.text

        except Exception as e:
            if "503" in str(e):
                st.warning("AI service is temporarily busy. Try again later.")
            elif "429" in str(e):
                st.warning("API usage limit reached.")
            else:
                st.error("Unable to generate the AI report.")




if st.session_state["ai_report"]:
    st.success("Report generated successfully!")
    st.markdown(st.session_state["ai_report"])

    st.download_button(
        label="Download AI Report",
        data=st.session_state["ai_report"],
        file_name="blinkit_management_report.md",
        mime="text/markdown"
    )