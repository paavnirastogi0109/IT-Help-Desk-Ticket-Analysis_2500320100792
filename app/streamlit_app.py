from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT/"data/clean/tickets_clean.csv",parse_dates=["created_at","closed_at"])
st.set_page_config(page_title="IT Help-Desk Analysis",layout="wide")
st.title("IT Help-Desk Ticket Analysis")
st.caption("Data source: reproducible synthetic help-desk ticket dataset generated for this project.")
for col in ["priority","category","status","assignee_group"]:
    options=sorted(df[col].dropna().unique())
    selected=st.sidebar.multiselect(f"Filter by {col.title()}",options,default=options)
    df=df[df[col].isin(selected)]
closed=df[df.resolution_hours.notna()]
breach=closed.sla_breached.dropna()
a,b,c,d=st.columns(4)
a.metric("Total Tickets",len(df)); b.metric("Closed Tickets",len(closed))
c.metric("Avg Resolution (hrs)",f"{closed.resolution_hours.mean():.2f}" if len(closed) else "N/A")
d.metric("SLA Breach %",f"{100*breach.mean():.1f}%" if len(breach) else "N/A")
left,right=st.columns(2)
left.plotly_chart(px.bar(df,x="priority",title="Tickets by Priority"),use_container_width=True)
right.plotly_chart(px.bar(df,x="category",title="Tickets by Category"),use_container_width=True)
trend=df.dropna(subset=["created_at"]).assign(month=lambda x:x.created_at.dt.to_period("M").astype(str)).groupby("month").size().reset_index(name="tickets")
st.plotly_chart(px.line(trend,x="month",y="tickets",markers=True,title="Monthly Ticket Volume"),use_container_width=True)
