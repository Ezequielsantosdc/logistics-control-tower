import csv
from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Logistics Control Tower", page_icon="📊", layout="wide")
DATA = Path(__file__).parents[1] / "data" / "shipments.csv"
with DATA.open() as file:
    rows = list(csv.DictReader(file))

st.title("Logistics Control Tower")
st.caption("Painel demonstrativo de visibilidade operacional")
col1, col2, col3 = st.columns(3)
col1.metric("Entregas", len(rows))
col2.metric("OTIF", f"{sum(r['status']=='Delivered' for r in rows)/len(rows)*100:.1f}%")
col3.metric("Risco", sum(r['status']=='At Risk' for r in rows))
st.subheader("Embarques")
st.dataframe(rows, use_container_width=True, hide_index=True)
