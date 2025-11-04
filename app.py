import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import os

# Set page configuration
st.set_page_config(
    page_title="Sales Dashboard / 销售仪表板",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Language configuration
def get_translations(language):
    translations = {
        'english': {
            'title': "📊 Sales Performance Dashboard",
            'filters': "Filters",
            'select_periods': "Select Period(s):",
            'select_regions': "Select Region(s):",
            'select_product_groups': "Select Product Group(s):",
            'select_business_types': "Select Business Type(s):",
            'kpi_title': "Key Performance Indicators",
            'total_sales': "Total Sales",
            'total_margin': "Total Margin",
            'avg_margin_pct': "Avg Margin %",
            'avg_unit_margin': "Avg Unit Margin",
            'total_quantity': "Total Quantity",
            'margin_analysis': "📈 Margin Analysis",
            'margin_trend_title': "Margin Percentage Trend by Period",
            'profitability_dist': "Profitability Distribution",
            'margin_by_product_group': "Margin Percentage by Product Group",
            'top_customers_margin': "Top 10 Customers by Total Margin",
            'high_low_margin': "High vs Low Margin Products (Top 5 Each)",
            'regional_performance': "Regional Performance: Sales vs Margin %",
            'sales_analysis': "💰 Sales Analysis",
            'sales_trend': "Sales Trend by Period",
            'top_products_sales': "Top 10 Products by Sales",
            'detailed_data': "📋 Detailed Data",
            'download_data': "Download Filtered Data as CSV",
            'data_summary': "📊 Data Summary",
            'total_records': "Total Records",
            'date_range': "Date Range",
            'unique_customers': "Unique Customers",
            'unique_products': "Unique Products",
            'overall_margin': "Overall Margin %",
            'margin_summary': "📈 Margin Summary",
            'file_status': "📁 File Status",
            'no_data': "No data available for the selected filters",
            'no_product_data': "No product data available for the selected filters",
            'no_regional_data': "No regional data available for the selected filters",
            'no_customer_data': "No customer data available for the selected filters",
            'no_margin_trend': "No margin trend data available for the selected filters",
            'no_profitability_data': "No profitability data available for the selected filters",
            'no_product_group_margin': "No product group margin data available",
            'no_customer_margin': "No customer margin data available",
            'no_product_margin_analysis': "No product margin analysis data available",
            'no_regional_margin': "No regional margin data available",
            'language': "Language / 语言",
            'period': "Period",
            'region': "Region",
            'product_group': "Product Group",
            'business_type': "Business Type",
            'sales_amount': "Sales Amount ($)",
            'margin_amount': "Margin ($)",
            'margin_pct': "Margin Percentage (%)",
            'customer': "Customer",
            'product': "Product",
            'high': "High",
            'medium': "Medium",
            'low': "Low",
            'loss': "Loss",
            'transactions': "transactions",
            'cash_flow_title': "💵 Cash Flow Statement",
            'cash_flow_description': "Monthly sales are collected in the following month. Expenses are paid in the following month.",
            'opening_balance': "Opening Cash Balance",
            'cash_inflows': "Cash Inflows (Collections)",
            'cash_outflows': "Cash Outflows (Payments)",
            'net_cash_flow': "Net Cash Flow",
            'closing_balance': "Closing Cash Balance",
            'cash_flow_trend': "Cash Flow Trend",
            'month': "Month",
            'cash_balance': "Cash Balance ($)",
            'collections': "Collections",
            'payments': "Payments",
            'net_flow': "Net Flow",
            'cash_position': "Cash Position",
            'sales_performance_title': "👥 Sales Team Performance",
            'sales_rep': "Sales Representative",
            'total_sales_rep': "Total Sales per Rep",
            'total_margin_rep': "Total Margin per Rep",
            'avg_deal_size': "Average Deal Size",
            'deals_count': "Number of Deals",
            'performance_ranking': "Sales Performance Ranking",
            'region_performance': "Regional Performance by Rep",
            'product_specialization': "Product Specialization by Rep",
            'customer_retention': "Customer Retention by Rep",
            'sales_trend_by_rep': "Sales Trend by Representative",
            'margin_trend_by_rep': "Margin Trend by Representative",
            'top_performers': "Top Performers",
            'performance_metrics': "Performance Metrics",
            'conversion_rate': "Conversion Rate",
            'sales_growth': "Sales Growth",
            'customer_satisfaction': "Customer Satisfaction",
            'target_achievement': "Target Achievement"
        },
        'chinese': {
            'title': "📊 销售业绩仪表板",
            'filters': "筛选条件",
            'select_periods': "选择期间:",
            'select_regions': "选择地区:",
            'select_product_groups': "选择产品组:",
            'select_business_types': "选择业务类型:",
            'kpi_title': "关键绩效指标",
            'total_sales': "总销售额",
            'total_margin': "总利润",
            'avg_margin_pct': "平均利润率%",
            'avg_unit_margin': "平均单位利润",
            'total_quantity': "总数量",
            'margin_analysis': "📈 利润分析",
            'margin_trend_title': "各期间利润率趋势",
            'profitability_dist': "盈利能力分布",
            'margin_by_product_group': "按产品组划分的利润率",
            'top_customers_margin': "按总利润排名前10客户",
            'high_low_margin': "高利润 vs 低利润产品 (各前5名)",
            'regional_performance': "区域表现: 销售额 vs 利润率%",
            'sales_analysis': "💰 销售分析",
            'sales_trend': "各期间销售趋势",
            'top_products_sales': "按销售额排名前10产品",
            'detailed_data': "📋 详细数据",
            'download_data': "下载筛选数据为CSV",
            'data_summary': "📊 数据摘要",
            'total_records': "总记录数",
            'date_range': "日期范围",
            'unique_customers': "唯一客户数",
            'unique_products': "唯一产品数",
            'overall_margin': "整体利润率%",
            'margin_summary': "📈 利润摘要",
            'file_status': "📁 文件状态",
            'no_data': "所选筛选条件下无可用数据",
            'no_product_data': "所选筛选条件下无产品数据",
            'no_regional_data': "所选筛选条件下无区域数据",
            'no_customer_data': "所选筛选条件下无客户数据",
            'no_margin_trend': "所选筛选条件下无利润趋势数据",
            'no_profitability_data': "所选筛选条件下无盈利能力数据",
            'no_product_group_margin': "无产品组利润数据",
            'no_customer_margin': "无客户利润数据",
            'no_product_margin_analysis': "无产品利润分析数据",
            'no_regional_margin': "无区域利润数据",
            'language': "Language / 语言",
            'period': "期间",
            'region': "地区",
            'product_group': "产品组",
            'business_type': "业务类型",
            'sales_amount': "销售额 ($)",
            'margin_amount': "利润 ($)",
            'margin_pct': "利润率 (%)",
            'customer': "客户",
            'product': "产品",
            'high': "高",
            'medium': "中",
            'low': "低",
            'loss': "亏损",
            'transactions': "笔交易",
            'cash_flow_title': "💵 现金流量表",
            'cash_flow_description': "当月销售额在下月收款，当月费用在下月支付。",
            'opening_balance': "期初现金余额",
            'cash_inflows': "现金流入 (收款)",
            'cash_outflows': "现金流出 (付款)",
            'net_cash_flow': "净现金流量",
            'closing_balance': "期末现金余额",
            'cash_flow_trend': "现金流量趋势",
            'month': "月份",
            'cash_balance': "现金余额 ($)",
            'collections': "收款",
            'payments': "付款",
            'net_flow': "净流量",
            'cash_position': "现金状况",
            'sales_performance_title': "👥 销售团队绩效",
            'sales_rep': "销售代表",
            'total_sales_rep': "各代表总销售额",
            'total_margin_rep': "各代表总利润",
            'avg_deal_size': "平均交易规模",
            'deals_count': "交易数量",
            'performance_ranking': "销售绩效排名",
            'region_performance': "各代表区域表现",
            'product_specialization': "各代表产品专长",
            'customer_retention': "各代表客户留存",
            'sales_trend_by_rep': "各代表销售趋势",
            'margin_trend_by_rep': "各代表利润趋势",
            'top_performers': "顶级销售代表",
            'performance_metrics': "绩效指标",
            'conversion_rate': "转化率",
            'sales_growth': "销售增长",
            'customer_satisfaction': "客户满意度",
            'target_achievement': "目标达成率"
        }
    }
    return translations.get(language, translations['english'])


# Initialize session state for language at the very beginning
if 'language' not in st.session_state:
    st.session_state.language = 'english'


# Load data from Excel files
@st.cache_data
def load_data():
    try:
        # Load Product Master
        product_df = pd.read_excel('Product Master.xlsx', sheet_name='Sheet1')

        # Load Customer Master
        customer_df = pd.read_excel('Customer Master.xlsx', sheet_name='Customer Master')

        # Load Period Master
        period_df = pd.read_excel('Period Master.xlsx', sheet_name='Sheet1')

        # Load Sales Transaction
        sales_df = pd.read_excel('Sales Transaction.xlsx', sheet_name='Sales')

        # Clean column names (remove any extra spaces)
        product_df.columns = product_df.columns.str.strip()
        customer_df.columns = customer_df.columns.str.strip()
        period_df.columns = period_df.columns.str.strip()
        sales_df.columns = sales_df.columns.str.strip()

        return product_df, customer_df, period_df, sales_df

    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None, None, None, None


# Load the data
product_df, customer_df, period_df, sales_df = load_data()

if product_df is None or customer_df is None or period_df is None or sales_df is None:
    st.error("Failed to load data files. Please make sure all Excel files are in the same directory.")
    st.stop()


# Data preprocessing
def preprocess_data(sales_df, period_df, product_df, customer_df):
    # Create a copy to avoid SettingWithCopyWarning
    sales_df_clean = sales_df.copy()

    # Convert date columns to datetime
    sales_df_clean['Date'] = pd.to_datetime(sales_df_clean['Date'], format='%d.%m.%Y', errors='coerce')
    period_df['date_from'] = pd.to_datetime(period_df['date_from'], format='%d.%m.%Y', errors='coerce')
    period_df['date_to'] = pd.to_datetime(period_df['date_to'], format='%d.%m.%Y', errors='coerce')

    # Remove summary rows and rows with invalid dates from sales data
    sales_df_clean = sales_df_clean.dropna(subset=['Date'])

    # Clean numeric columns - remove any non-numeric values and convert to float
    numeric_columns = ['quantity', 'sales_amount', 'direct_cost', 'expenses', 'margin', 'unit_margin']
    for col in numeric_columns:
        if col in sales_df_clean.columns:
            sales_df_clean[col] = pd.to_numeric(sales_df_clean[col], errors='coerce')

    # Add period to sales data
    def get_period(date):
        for _, row in period_df.iterrows():
            if row['date_from'] <= date <= row['date_to']:
                return row['period']
        return None

    sales_df_clean['period'] = sales_df_clean['Date'].apply(get_period)

    # Calculate additional margin metrics
    sales_df_clean['margin_percentage'] = (sales_df_clean['margin'] / sales_df_clean['sales_amount'] * 100).round(2)
    sales_df_clean['profitability'] = sales_df_clean['margin_percentage'].apply(
        lambda x: 'High' if x > 20 else 'Medium' if x > 10 else 'Low' if x >= 0 else 'Loss'
    )

    # Merge with other dataframes
    sales_enriched = sales_df_clean.merge(product_df, on='prod_id', how='left')
    sales_enriched = sales_enriched.merge(customer_df, on='cust_id', how='left')

    return sales_enriched


# Cash Flow Calculation Function
def calculate_cash_flow(sales_enriched, period_df):
    # Group by period to get monthly totals
    monthly_data = sales_enriched.groupby('period').agg({
        'sales_amount': 'sum',
        'expenses': 'sum',
        'direct_cost': 'sum'
    }).reset_index()

    # Sort periods chronologically
    monthly_data = monthly_data.sort_values('period')

    # Create cash flow statement
    cash_flow_data = []
    opening_balance = 0  # Starting cash balance

    for i, period in enumerate(monthly_data['period']):
        current_month = monthly_data[monthly_data['period'] == period].iloc[0]

        # Cash inflows: Sales from previous month (collected this month)
        if i == 0:
            cash_inflows = 0  # No collections in first month
        else:
            previous_month = monthly_data.iloc[i - 1]
            cash_inflows = previous_month['sales_amount']

        # Cash outflows: Expenses from previous month (paid this month)
        if i == 0:
            cash_outflows = 0  # No payments in first month
        else:
            previous_month = monthly_data.iloc[i - 1]
            cash_outflows = previous_month['expenses'] + previous_month['direct_cost']

        # Calculate net cash flow and closing balance
        net_cash_flow = cash_inflows - cash_outflows
        closing_balance = opening_balance + net_cash_flow

        cash_flow_data.append({
            'period': period,
            'opening_balance': opening_balance,
            'cash_inflows': cash_inflows,
            'cash_outflows': cash_outflows,
            'net_cash_flow': net_cash_flow,
            'closing_balance': closing_balance
        })

        # Next month's opening balance is this month's closing balance
        opening_balance = closing_balance

    return pd.DataFrame(cash_flow_data)


# Sales Performance Analysis Function
def analyze_sales_performance(sales_enriched):
    # Sales rep performance metrics
    rep_performance = sales_enriched.groupby('sales_rep').agg({
        'sales_amount': ['sum', 'count', 'mean'],
        'margin': 'sum',
        'cust_id': 'nunique',
        'quantity': 'sum'
    }).reset_index()

    # Flatten column names
    rep_performance.columns = ['sales_rep', 'total_sales', 'deal_count', 'avg_deal_size', 'total_margin',
                               'unique_customers', 'total_quantity']

    # Calculate additional metrics
    rep_performance['margin_percentage'] = (
                rep_performance['total_margin'] / rep_performance['total_sales'] * 100).round(2)
    rep_performance['avg_deal_size'] = rep_performance['avg_deal_size'].round(2)

    # Rank sales reps
    rep_performance['sales_rank'] = rep_performance['total_sales'].rank(ascending=False)
    rep_performance['margin_rank'] = rep_performance['total_margin'].rank(ascending=False)

    return rep_performance.sort_values('total_sales', ascending=False)


# Preprocess the data
sales_enriched = preprocess_data(sales_df, period_df, product_df, customer_df)

# Calculate cash flow
cash_flow_df = calculate_cash_flow(sales_enriched, period_df)

# Analyze sales performance
sales_performance_df = analyze_sales_performance(sales_enriched)

# Get translations - NOW this happens AFTER session state is initialized
t = get_translations(st.session_state.language)

# Dashboard Title
st.title(t['title'])

# Language selector in sidebar
st.sidebar.header("🌐 Language / 语言")
language_option = st.sidebar.selectbox(
    t['language'],
    options=['english', 'chinese'],
    index=0 if st.session_state.language == 'english' else 1,
    key='language_selector'
)

# Update language if changed
if language_option != st.session_state.language:
    st.session_state.language = language_option
    st.rerun()

# Update translations after language change
t = get_translations(st.session_state.language)

# Sidebar filters
st.sidebar.header(t['filters'])

# Period filter
periods = sorted(sales_enriched['period'].dropna().unique())
selected_periods = st.sidebar.multiselect(
    t['select_periods'],
    options=periods,
    default=periods
)

# Region filter
regions = sorted(sales_enriched['region'].dropna().unique())
selected_regions = st.sidebar.multiselect(
    t['select_regions'],
    options=regions,
    default=regions
)

# Product Group filter
product_groups = sorted(sales_enriched['product_group'].dropna().unique())
selected_product_groups = st.sidebar.multiselect(
    t['select_product_groups'],
    options=product_groups,
    default=product_groups
)

# Business Type filter
business_types = sorted(sales_enriched['business_type'].dropna().unique())
selected_business_types = st.sidebar.multiselect(
    t['select_business_types'],
    options=business_types,
    default=business_types
)

# Sales Rep filter
sales_reps = sorted(sales_enriched['sales_rep'].dropna().unique())
selected_sales_reps = st.sidebar.multiselect(
    "Select Sales Representative(s):",
    options=sales_reps,
    default=sales_reps
)

# Apply filters
filtered_data = sales_enriched[
    (sales_enriched['period'].isin(selected_periods)) &
    (sales_enriched['region'].isin(selected_regions)) &
    (sales_enriched['product_group'].isin(selected_product_groups)) &
    (sales_enriched['business_type'].isin(selected_business_types)) &
    (sales_enriched['sales_rep'].isin(selected_sales_reps))
    ].copy()

# Recalculate cash flow with filtered data
filtered_cash_flow_df = calculate_cash_flow(filtered_data, period_df)

# Recalculate sales performance with filtered data
filtered_sales_performance = analyze_sales_performance(filtered_data)

# KPI Metrics
st.header(t['kpi_title'])

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    total_sales = filtered_data['sales_amount'].sum()
    st.metric(t['total_sales'], f"${total_sales:,.0f}")

with col2:
    total_margin = filtered_data['margin'].sum()
    st.metric(t['total_margin'], f"${total_margin:,.0f}")

with col3:
    avg_margin_percentage = (filtered_data['margin'].sum() / filtered_data['sales_amount'].sum() * 100) if \
    filtered_data['sales_amount'].sum() > 0 else 0
    st.metric(t['avg_margin_pct'], f"{avg_margin_percentage:.1f}%")

with col4:
    avg_unit_margin = filtered_data['unit_margin'].mean()
    st.metric(t['avg_unit_margin'], f"${avg_unit_margin:.2f}")

with col5:
    total_quantity = filtered_data['quantity'].sum()
    st.metric(t['total_quantity'], f"{total_quantity:,}")

# Sales Team Performance Section
st.header(t['sales_performance_title'])

if not filtered_sales_performance.empty:
    # Top Performers KPI
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        top_sales_rep = filtered_sales_performance.iloc[0]['sales_rep']
        top_sales = filtered_sales_performance.iloc[0]['total_sales']
        st.metric("🏆 Top Sales Rep", f"{top_sales_rep}", f"${top_sales:,.0f}")

    with col2:
        top_margin_rep = filtered_sales_performance.loc[filtered_sales_performance['total_margin'].idxmax()][
            'sales_rep']
        top_margin = filtered_sales_performance['total_margin'].max()
        st.metric("💰 Top Margin Rep", f"{top_margin_rep}", f"${top_margin:,.0f}")

    with col3:
        avg_deal_size = filtered_sales_performance['avg_deal_size'].mean()
        st.metric("📊 Avg Deal Size", f"${avg_deal_size:,.0f}")

    with col4:
        total_deals = filtered_sales_performance['deal_count'].sum()
        st.metric("📈 Total Deals", f"{total_deals:,}")

    # Sales Performance Charts
    col1, col2 = st.columns(2)

    with col1:
        # Sales by Representative
        fig_sales_reps = px.bar(
            filtered_sales_performance,
            x='total_sales',
            y='sales_rep',
            orientation='h',
            title=t['total_sales_rep'],
            labels={'total_sales': t['sales_amount'], 'sales_rep': t['sales_rep']},
            color='total_sales',
            color_continuous_scale='Viridis'
        )
        fig_sales_reps.update_layout(height=400)
        st.plotly_chart(fig_sales_reps, use_container_width=True)

    with col2:
        # Margin by Representative
        fig_margin_reps = px.bar(
            filtered_sales_performance,
            x='total_margin',
            y='sales_rep',
            orientation='h',
            title=t['total_margin_rep'],
            labels={'total_margin': t['margin_amount'], 'sales_rep': t['sales_rep']},
            color='margin_percentage',
            color_continuous_scale='RdYlGn'
        )
        fig_margin_reps.update_layout(height=400)
        st.plotly_chart(fig_margin_reps, use_container_width=True)

    # Performance Details
    col1, col2 = st.columns(2)

    with col1:
        # Deal Size vs Deal Count
        fig_deal_analysis = px.scatter(
            filtered_sales_performance,
            x='deal_count',
            y='avg_deal_size',
            size='total_sales',
            color='sales_rep',
            title="Deal Analysis: Volume vs Size",
            labels={'deal_count': 'Number of Deals', 'avg_deal_size': 'Average Deal Size ($)'},
            size_max=60
        )
        fig_deal_analysis.update_layout(height=400)
        st.plotly_chart(fig_deal_analysis, use_container_width=True)

    with col2:
        # Sales Trend by Representative
        rep_trend = filtered_data.groupby(['period', 'sales_rep']).agg({
            'sales_amount': 'sum',
            'margin': 'sum'
        }).reset_index()

        if not rep_trend.empty:
            fig_rep_trend = px.line(
                rep_trend,
                x='period',
                y='sales_amount',
                color='sales_rep',
                title=t['sales_trend_by_rep'],
                labels={'period': t['period'], 'sales_amount': t['sales_amount'], 'sales_rep': t['sales_rep']}
            )
            fig_rep_trend.update_layout(height=400)
            st.plotly_chart(fig_rep_trend, use_container_width=True)

    # Performance Table
    st.subheader(t['performance_ranking'])
    performance_display = filtered_sales_performance[
        ['sales_rep', 'total_sales', 'total_margin', 'margin_percentage', 'deal_count', 'avg_deal_size',
         'unique_customers']].copy()
    performance_display.columns = [t['sales_rep'], t['sales_amount'], t['margin_amount'], t['margin_pct'],
                                   t['deals_count'], t['avg_deal_size'], 'Unique Customers']
    performance_display = performance_display.round(2)

    st.dataframe(performance_display, use_container_width=True)

else:
    st.info("No sales performance data available for the selected filters")

# Cash Flow Statement Section (existing code continues...)
st.header(t['cash_flow_title'])
st.write(t['cash_flow_description'])

if not filtered_cash_flow_df.empty:
    # Display cash flow table
    display_cash_flow = filtered_cash_flow_df.copy()
    display_cash_flow['opening_balance'] = display_cash_flow['opening_balance'].round(2)
    display_cash_flow['cash_inflows'] = display_cash_flow['cash_inflows'].round(2)
    display_cash_flow['cash_outflows'] = display_cash_flow['cash_outflows'].round(2)
    display_cash_flow['net_cash_flow'] = display_cash_flow['net_cash_flow'].round(2)
    display_cash_flow['closing_balance'] = display_cash_flow['closing_balance'].round(2)

    # Rename columns for display
    display_cash_flow.columns = [
        t['period'],
        t['opening_balance'],
        t['cash_inflows'],
        t['cash_outflows'],
        t['net_cash_flow'],
        t['closing_balance']
    ]

    st.dataframe(display_cash_flow, use_container_width=True)

    # Cash Flow Trend Chart
    col1, col2 = st.columns(2)

    with col1:
        fig_cash_trend = go.Figure()
        fig_cash_trend.add_trace(go.Scatter(
            x=filtered_cash_flow_df['period'],
            y=filtered_cash_flow_df['closing_balance'],
            mode='lines+markers+text',
            name=t['cash_balance'],
            line=dict(color='#00CC96', width=3),
            text=filtered_cash_flow_df['closing_balance'].round(0),
            texttemplate='$%{text:,.0f}',
            textposition='top center'
        ))
        fig_cash_trend.update_layout(
            title=t['cash_flow_trend'],
            xaxis_title=t['month'],
            yaxis_title=t['cash_balance'],
            height=400
        )
        st.plotly_chart(fig_cash_trend, use_container_width=True)

    with col2:
        # Cash flow components
        fig_cash_components = go.Figure()
        fig_cash_components.add_trace(go.Bar(
            x=filtered_cash_flow_df['period'],
            y=filtered_cash_flow_df['cash_inflows'],
            name=t['collections'],
            marker_color='#00CC96'
        ))
        fig_cash_components.add_trace(go.Bar(
            x=filtered_cash_flow_df['period'],
            y=filtered_cash_flow_df['cash_outflows'],
            name=t['payments'],
            marker_color='#EF553B'
        ))
        fig_cash_components.add_trace(go.Scatter(
            x=filtered_cash_flow_df['period'],
            y=filtered_cash_flow_df['net_cash_flow'],
            name=t['net_flow'],
            mode='lines+markers',
            line=dict(color='#636EFA', width=3),
            yaxis='y2'
        ))

        fig_cash_components.update_layout(
            title=t['cash_position'],
            xaxis_title=t['month'],
            yaxis_title='Amount ($)',
            yaxis2=dict(
                title=t['net_flow'] + ' ($)',
                overlaying='y',
                side='right'
            ),
            barmode='group',
            height=400
        )
        st.plotly_chart(fig_cash_components, use_container_width=True)

    # Current cash position
    current_cash = filtered_cash_flow_df['closing_balance'].iloc[-1] if len(filtered_cash_flow_df) > 0 else 0
    st.metric(t['closing_balance'], f"${current_cash:,.2f}")
else:
    st.info("No cash flow data available for the selected filters")

# ... (rest of your existing margin analysis, sales analysis, and detailed data sections remain the same)

# Margin Analysis Section
st.header(t['margin_analysis'])

# Row 1: Margin Trend and Profitability Distribution
col1, col2 = st.columns(2)

with col1:
    # Margin trend by period
    margin_trend = filtered_data.groupby('period').agg({
        'sales_amount': 'sum',
        'margin': 'sum'
    }).reset_index()

    if not margin_trend.empty:
        margin_trend['margin_percentage'] = (margin_trend['margin'] / margin_trend['sales_amount'] * 100).round(2)

        fig_margin_trend = go.Figure()
        fig_margin_trend.add_trace(go.Scatter(
            x=margin_trend['period'],
            y=margin_trend['margin_percentage'],
            mode='lines+markers+text',
            name=t['margin_pct'],
            line=dict(color='#2E8B57', width=3),
            text=margin_trend['margin_percentage'],
            texttemplate='%{text:.1f}%',
            textposition='top center'
        ))
        fig_margin_trend.update_layout(
            title=t['margin_trend_title'],
            xaxis_title=t['period'],
            yaxis_title=t['margin_pct'],
            height=400,
            yaxis=dict(ticksuffix='%')
        )
        st.plotly_chart(fig_margin_trend, use_container_width=True)
    else:
        st.info(t['no_margin_trend'])

with col2:
    # Profitability distribution
    profitability_dist = filtered_data['profitability'].value_counts().reset_index()
    profitability_dist.columns = ['profitability', 'count']

    # Translate profitability labels for Chinese
    if st.session_state.language == 'chinese':
        label_map = {'High': t['high'], 'Medium': t['medium'], 'Low': t['low'], 'Loss': t['loss']}
        profitability_dist['profitability'] = profitability_dist['profitability'].map(label_map)

    if not profitability_dist.empty:
        colors = {'High': '#2E8B57', 'Medium': '#FFA500', 'Low': '#FFD700', 'Loss': '#FF4500'}
        if st.session_state.language == 'chinese':
            colors = {t['high']: '#2E8B57', t['medium']: '#FFA500', t['low']: '#FFD700', t['loss']: '#FF4500'}

        fig_profitability = px.pie(
            profitability_dist,
            values='count',
            names='profitability',
            title=t['profitability_dist'],
            color='profitability',
            color_discrete_map=colors,
            hole=0.4
        )
        fig_profitability.update_layout(height=400)
        st.plotly_chart(fig_profitability, use_container_width=True)
    else:
        st.info(t['no_profitability_data'])

# ... (continue with the rest of your existing code)

# Sales Analysis Section
st.header(t['sales_analysis'])

# Row 2: Sales Trend and Product Performance
col1, col2 = st.columns(2)

with col1:
    # Sales trend by period
    sales_trend = filtered_data.groupby('period').agg({
        'sales_amount': 'sum',
        'margin': 'sum'
    }).reset_index()

    if not sales_trend.empty:
        fig_trend = go.Figure()
        fig_trend.add_trace(go.Scatter(
            x=sales_trend['period'],
            y=sales_trend['sales_amount'],
            mode='lines+markers',
            name=t['sales_amount'],
            line=dict(color='#1f77b4')
        ))
        fig_trend.add_trace(go.Scatter(
            x=sales_trend['period'],
            y=sales_trend['margin'],
            mode='lines+markers',
            name=t['margin_amount'],
            line=dict(color='#ff7f0e')
        ))
        fig_trend.update_layout(
            title=t['sales_trend'],
            xaxis_title=t['period'],
            yaxis_title=t['sales_amount'],
            height=400
        )
        st.plotly_chart(fig_trend, use_container_width=True)
    else:
        st.info(t['no_data'])

with col2:
    # Top products by sales
    top_products = filtered_data.groupby(['prod_id', 'description']).agg({
        'sales_amount': 'sum',
        'margin': 'sum',
        'quantity': 'sum'
    }).reset_index()

    if not top_products.empty:
        top_products = top_products.nlargest(10, 'sales_amount')
        fig_products = px.bar(
            top_products,
            x='sales_amount',
            y='description',
            orientation='h',
            title=t['top_products_sales'],
            labels={'sales_amount': t['sales_amount'], 'description': t['product']}
        )
        fig_products.update_layout(height=400)
        st.plotly_chart(fig_products, use_container_width=True)
    else:
        st.info(t['no_product_data'])

# Detailed Data View
st.header(t['detailed_data'])

# Data table with important columns
display_columns = [
    'Date', 'period', 'cust_id', 'name', 'region', 'prod_id', 'description',
    'product_group', 'quantity', 'sales_amount', 'margin', 'unit_margin',
    'margin_percentage', 'profitability', 'business_type', 'sales_rep'
]

# Convert to proper types for display
display_data = filtered_data[display_columns].copy()
display_data['Date'] = display_data['Date'].dt.strftime('%Y-%m-%d')
display_data['sales_amount'] = display_data['sales_amount'].round(2)
display_data['margin'] = display_data['margin'].round(2)
display_data['unit_margin'] = display_data['unit_margin'].round(2)
display_data['margin_percentage'] = display_data['margin_percentage'].round(1)

st.dataframe(
    display_data.sort_values('Date', ascending=False),
    use_container_width=True,
    height=400
)

# Export functionality
csv = display_data.to_csv(index=False)
st.download_button(
    label=t['download_data'],
    data=csv,
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)

# Data summary in sidebar
st.sidebar.header(t['data_summary'])
st.sidebar.write(f"{t['total_records']}: {len(filtered_data):,}")
st.sidebar.write(
    f"{t['date_range']}: {filtered_data['Date'].min().strftime('%Y-%m-%d')} to {filtered_data['Date'].max().strftime('%Y-%m-%d')}")
st.sidebar.write(f"{t['unique_customers']}: {filtered_data['cust_id'].nunique()}")
st.sidebar.write(f"{t['unique_products']}: {filtered_data['prod_id'].nunique()}")
st.sidebar.write(f"{t['overall_margin']}: {avg_margin_percentage:.1f}%")

# Sales Performance Summary in Sidebar
if not filtered_sales_performance.empty:
    st.sidebar.header("👥 Sales Team Summary")
    top_rep = filtered_sales_performance.iloc[0]['sales_rep']
    top_sales = filtered_sales_performance.iloc[0]['total_sales']
    st.sidebar.write(f"Top Performer: {top_rep}")
    st.sidebar.write(f"Top Sales: ${top_sales:,.0f}")
    st.sidebar.write(f"Active Reps: {len(filtered_sales_performance)}")

# Cash flow summary in sidebar
if not filtered_cash_flow_df.empty:
    st.sidebar.header("💰 Cash Summary")
    current_cash = filtered_cash_flow_df['closing_balance'].iloc[-1]
    st.sidebar.write(f"Current Cash: ${current_cash:,.2f}")

    total_collections = filtered_cash_flow_df['cash_inflows'].sum()
    total_payments = filtered_cash_flow_df['cash_outflows'].sum()
    st.sidebar.write(f"Total Collections: ${total_collections:,.2f}")
    st.sidebar.write(f"Total Payments: ${total_payments:,.2f}")

# Margin summary in sidebar
st.sidebar.header(t['margin_summary'])
profitability_summary = filtered_data['profitability'].value_counts()

# Translate profitability labels for display
if st.session_state.language == 'chinese':
    label_map = {'High': t['high'], 'Medium': t['medium'], 'Low': t['low'], 'Loss': t['loss']}
    translated_summary = {}
    for level, count in profitability_summary.items():
        translated_level = label_map.get(level, level)
        translated_summary[translated_level] = count
    profitability_summary = translated_summary

for level, count in profitability_summary.items():
    st.sidebar.write(f"{level}: {count} {t['transactions']}")

# File check in sidebar
st.sidebar.header(t['file_status'])
required_files = [
    'Product Master.xlsx',
    'Customer Master.xlsx',
    'Period Master.xlsx',
    'Sales Transaction.xlsx'
]

for file in required_files:
    if os.path.exists(file):
        st.sidebar.success(f"✓ {file}")
    else:
        st.sidebar.error(f"✗ {file}")