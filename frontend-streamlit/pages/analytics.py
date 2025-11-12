import streamlit as st
from datetime import datetime
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np

def render_analytics(token: str, user: dict):
    """Render the analytics page"""
    st.title("Analytics")
    
    # Create sample data for demonstration
    dates = pd.date_range(start='2025-01-01', end='2025-10-31', freq='M')
    revenue = np.random.uniform(80000, 120000, size=len(dates))
    expenses = np.random.uniform(60000, 90000, size=len(dates))
    profit = revenue - expenses
    
    df = pd.DataFrame({
        'Date': dates,
        'Revenue': revenue,
        'Expenses': expenses,
        'Profit': profit
    })
    
    # Time period selector
    period = st.selectbox(
        "Select Time Period",
        ["Last 3 Months", "Last 6 Months", "Year to Date", "All Time"]
    )
    
    # Create the main P&L chart
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['Date'], y=df['Revenue'], name='Revenue'))
    fig.add_trace(go.Scatter(x=df['Date'], y=df['Expenses'], name='Expenses'))
    fig.add_trace(go.Scatter(x=df['Date'], y=df['Profit'], name='Profit'))
    
    fig.update_layout(
        title='P&L Overview',
        xaxis_title='Date',
        yaxis_title='Amount ($)',
        template='plotly_white'
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Show summary metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(
            label="Total Revenue",
            value=f"${df['Revenue'].sum():,.0f}",
            delta=f"{((df['Revenue'].iloc[-1] / df['Revenue'].iloc[-2]) - 1) * 100:.1f}%"
        )
    
    with col2:
        st.metric(
            label="Total Expenses",
            value=f"${df['Expenses'].sum():,.0f}",
            delta=f"{((df['Expenses'].iloc[-1] / df['Expenses'].iloc[-2]) - 1) * 100:.1f}%"
        )
    
    with col3:
        st.metric(
            label="Net Profit",
            value=f"${df['Profit'].sum():,.0f}",
            delta=f"{((df['Profit'].iloc[-1] / df['Profit'].iloc[-2]) - 1) * 100:.1f}%"
        )
    
    # Show detailed breakdown if user has appropriate role
    if user['role'] in ['admin', 'finance_team']:
        st.write("### Detailed Breakdown")
        st.dataframe(df)