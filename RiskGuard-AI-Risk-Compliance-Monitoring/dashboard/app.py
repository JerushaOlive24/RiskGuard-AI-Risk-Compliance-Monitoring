"""RiskGuard Streamlit dashboard."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
from src.config import CSV_PATH
from src.data_quality import load_data, quality_report
from src.risk_scoring import assess_risks
from src.anomaly_detection import add_anomaly_flags
from src.genai_explainer import explain_transaction

st.set_page_config(page_title="RiskGuard", page_icon="🛡️", layout="wide")
st.title("🛡️ RiskGuard")
st.caption("AI-assisted expense risk screening | Synthetic learning project")

if not CSV_PATH.exists():
    st.warning("Dataset not found. In the project root, run: python -m src.generate_dataset")
    st.stop()

df = load_data()
quality = quality_report(df)
assessed = add_anomaly_flags(assess_risks(df))

c1, c2, c3, c4 = st.columns(4)
c1.metric("Expense claims", f"{len(assessed):,}")
c2.metric("Total claimed", f"₹{assessed['Amount'].sum():,.0f}")
c3.metric("High-risk flags", int((assessed["Risk_Level"] == "High").sum()))
c4.metric("ML anomalies", int(assessed["ML_Anomaly"].sum()))

st.subheader("Risk overview")
left, right = st.columns(2)
with left:
    st.write("Claims by risk level")
    st.bar_chart(assessed["Risk_Level"].value_counts())
with right:
    st.write("Claims by department")
    st.bar_chart(assessed.groupby("Department")["Amount"].sum())

st.subheader("Filter and review transactions")
risk_filter = st.multiselect(
    "Risk level", ["Low", "Medium", "High"],
    default=["Medium", "High"]
)
department_filter = st.multiselect(
    "Department", sorted(assessed["Department"].unique()),
    default=sorted(assessed["Department"].unique())
)
filtered = assessed[
    assessed["Risk_Level"].isin(risk_filter)
    & assessed["Department"].isin(department_filter)
]
display_cols = [
    "Expense_ID", "Employee_ID", "Department", "Expense_Category",
    "Amount", "Risk_Score", "Risk_Level", "ML_Anomaly"
]
st.dataframe(filtered[display_cols], use_container_width=True, hide_index=True)

st.subheader("Explain a flagged transaction")
if not filtered.empty:
    selected_id = st.selectbox("Choose an expense ID", filtered["Expense_ID"].tolist())
    selected = filtered.loc[filtered["Expense_ID"] == selected_id].iloc[0]
    if st.button("Generate explanation"):
        st.info(explain_transaction(selected))
else:
    st.info("No transactions match the selected filters.")

with st.expander("Data quality summary"):
    st.json(quality)

st.caption(
    "Important: RiskGuard uses illustrative rules and synthetic data. "
    "Flags are not proof of fraud or misconduct. A qualified human reviewer "
    "must verify evidence before taking action."
)
