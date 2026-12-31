import pandas as pd
import streamlit as st
from clean import clean

st.set_page_config(page_title="Sales Dashboard", layout="wide")
st.title("Sales Data Cleaner and Dashboard")

file = st.file_uploader("Upload a sales CSV (or view the practice data)", type="csv")
raw = pd.read_csv(file if file else "messy_sales.csv")

needed = {"Order ID", "Date", "Region", "Product", "Quantity", "Price"}
if needed - set(raw.columns):
    st.error(f"Missing columns: {', '.join(sorted(needed - set(raw.columns)))}")
    st.stop()

df, report = clean(raw)

regions = st.multiselect("Region", sorted(df["Region"].unique()), default=sorted(df["Region"].unique()))
view = df[df["Region"].isin(regions)]
if view.empty:
    st.info("No data for this selection.")
    st.stop()

a, b, c = st.columns(3)
a.metric("Revenue", f"₹{view['Revenue'].sum():,.0f}")
b.metric("Orders", f"{view['Order ID'].nunique():,}")
c.metric("Average order", f"₹{view['Revenue'].sum() / view['Order ID'].nunique():,.0f}")

st.subheader("Monthly revenue")
st.line_chart(view.groupby(view["Date"].dt.strftime("%Y-%m"))["Revenue"].sum())

left, right = st.columns(2)
left.subheader("By product")
left.bar_chart(view.groupby("Product")["Revenue"].sum())
right.subheader("By region")
right.bar_chart(view.groupby("Region")["Revenue"].sum())

with st.expander("What was cleaned"):
    st.table(pd.Series(report, name="Count"))

st.download_button("Download cleaned CSV", df.to_csv(index=False), "clean_sales.csv", "text/csv")
