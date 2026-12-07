import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import pandas as pd
import plotly.express as px
from storage.db_connection import get_connection

st.set_page_config(page_title="Data Quality Platform", page_icon="📊", layout="wide")

def load_scan_history():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM scans ORDER BY scanned_at DESC", conn)
    conn.close()
    return df

def load_issues(scan_id):
    conn = get_connection()
    df = pd.read_sql(f"SELECT * FROM issues WHERE scan_id = {scan_id}", conn)
    conn.close()
    return df

def load_recommendations(scan_id):
    conn = get_connection()
    df = pd.read_sql(f"SELECT * FROM recommendations WHERE scan_id = {scan_id}", conn)
    conn.close()
    return df

st.title("📊 Automated Data Quality Platform")
st.markdown("*Detect. Score. Fix. — Powered by Local LLM*")
st.divider()

scans = load_scan_history()

if scans.empty:
    st.warning("No scans found. Run main.py first to scan a dataset.")
else:
    latest = scans.iloc[0]

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Latest Quality Score", f"{latest['quality_score']}/100")
    col2.metric("Total Rows Scanned", latest['total_rows'])
    col3.metric("Total Columns", latest['total_columns'])
    col4.metric("Total Scans Run", len(scans))

    st.divider()

    st.subheader("📈 Quality Score Over Time")
    if len(scans) > 1:
        fig = px.line(scans, x='scanned_at', y='quality_score', markers=True, color_discrete_sequence=["#2563EB"])
        fig.update_layout(yaxis_range=[0, 100])
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Run more scans to see the quality trend over time.")

    st.divider()

    st.subheader("🔍 Inspect a Scan")
    scan_options = {f"Scan #{row['id']} — {row['dataset_name']} — Score: {row['quality_score']}/100": row['id'] for _, row in scans.iterrows()}
    selected_label = st.selectbox("Select a scan:", list(scan_options.keys()))
    selected_scan_id = scan_options[selected_label]

    issues = load_issues(selected_scan_id)

    if not issues.empty:
        st.divider()
        st.subheader("⚠️ Issues Found")

        col1, col2 = st.columns(2)

        with col1:
            issue_counts = issues.groupby('issue_type')['affected_rows'].sum().reset_index()
            fig2 = px.bar(issue_counts, x='issue_type', y='affected_rows', title='Affected Rows by Issue Type', color='issue_type')
            st.plotly_chart(fig2, use_container_width=True)

        with col2:
            severity_counts = issues['severity'].value_counts().reset_index()
            severity_counts.columns = ['severity', 'count']
            fig3 = px.pie(severity_counts, values='count', names='severity', title='Issues by Severity')
            st.plotly_chart(fig3, use_container_width=True)

        st.dataframe(issues, use_container_width=True)

    recommendations = load_recommendations(selected_scan_id)

    if not recommendations.empty:
        st.divider()
        st.subheader("🤖 AI Generated Recommendations")

        for _, row in recommendations.iterrows():
            if row['issue_type'] == 'root_cause':
                with st.expander("🔍 Root Cause Analysis", expanded=True):
                    st.markdown(row['recommendation'])
            elif row['issue_type'] == 'fix_code':
                with st.expander("🛠️ Fix Code (Python & SQL)", expanded=False):
                    st.markdown(row['recommendation'])
            elif row['issue_type'] == 'business_impact':
                with st.expander("📉 Business Impact Assessment", expanded=False):
                    st.markdown(row['recommendation'])