import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import io

# Page configuration
st.set_page_config(
    page_title="Stock Analysis Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
.main-header {
    font-size: 2.5rem;
    color: #1f77b4;
    text-align: center;
    margin-bottom: 2rem;
}
.sidebar-header {
    font-size: 1.5rem;
    color: #2ca02c;
    margin-bottom: 1rem;
}
.metric-card {
    background-color: #f8f9fa;
    padding: 1rem;
    border-radius: 0.5rem;
    border-left: 4px solid #1f77b4;
    margin-bottom: 1rem;
}
</style>
""", unsafe_allow_html=True)

def load_data(uploaded_file):
    """Load and preprocess Excel file"""
    try:
        df = pd.read_excel(uploaded_file, engine='openpyxl')
        
        # Basic data cleaning
        df = df.dropna(how='all')
        df = df.loc[:, ~df.columns.str.contains('^Unnamed')]
        
        # Convert date columns if present
        date_columns = df.select_dtypes(include=['datetime64', 'object']).columns
        for col in date_columns:
            if df[col].dtype == 'object':
                try:
                    df[col] = pd.to_datetime(df[col])
                except:
                    pass
        
        return df, None
    except Exception as e:
        return None, str(e)

def identify_financial_metrics(df):
    """Identify financial metrics in the dataset"""
    financial_keywords = [
        'revenue', 'sales', 'profit', 'income', 'expense', 'ebitda', 'ebit',
        'net income', 'gross profit', 'operating profit', 'margin', 'ratio',
        'assets', 'liabilities', 'equity', 'debt', 'cash', 'flow', 'growth',
        'return', 'earning', 'dividend', 'price', 'value', 'book', 'market'
    ]
    
    numeric_columns = df.select_dtypes(include=[np.number]).columns.tolist()
    
    # Filter columns that contain financial keywords
    financial_columns = []
    for col in df.columns:
        col_lower = str(col).lower()
        if any(keyword in col_lower for keyword in financial_keywords):
            financial_columns.append(col)
    
    return financial_columns, numeric_columns

def create_trend_analysis(df, metric_columns):
    """Create trend analysis visualizations"""
    visualizations = []
    
    # Find date column
    date_column = None
    for col in df.columns:
        if pd.api.types.is_datetime64_any_dtype(df[col]):
            date_column = col
            break
    
    if date_column and metric_columns:
        for metric in metric_columns[:3]:  # Show first 3 metrics
            fig = px.line(df, x=date_column, y=metric, 
                         title=f'{metric} Trend Over Time',
                         markers=True)
            fig.update_layout(height=400)
            visualizations.append(fig)
    
    return visualizations

def create_comparative_analysis(df, metric_columns):
    """Create comparative analysis visualizations"""
    visualizations = []
    
    if len(metric_columns) >= 2:
        # Correlation heatmap
        corr_matrix = df[metric_columns].corr()
        fig = px.imshow(corr_matrix, 
                       title='Financial Metrics Correlation Matrix',
                       color_continuous_scale='RdBu_r',
                       aspect='auto')
        visualizations.append(fig)
        
        # Pair plot for top 4 metrics
        if len(metric_columns) >= 4:
            top_metrics = metric_columns[:4]
            fig = px.scatter_matrix(df[top_metrics], 
                                   title='Financial Metrics Pair Plot')
            fig.update_layout(height=600)
            visualizations.append(fig)
    
    return visualizations

def create_metric_dashboard(df, metric_columns):
    """Create metric dashboard with summary statistics"""
    visualizations = []
    
    # Summary statistics
    summary_stats = df[metric_columns].describe().T
    
    # Bar chart of means
    fig = px.bar(summary_stats.reset_index(), 
                x='index', y='mean',
                title='Average Values of Financial Metrics',
                labels={'index': 'Metric', 'mean': 'Average Value'})
    visualizations.append(fig)
    
    # Distribution plots for top metrics
    for metric in metric_columns[:3]:
        fig = px.histogram(df, x=metric, 
                          title=f'{metric} Distribution',
                          marginal='box')
        visualizations.append(fig)
    
    return visualizations

def main():
    """Main application function"""
    st.markdown('<h1 class="main-header">📊 Stock Analysis Dashboard</h1>', 
               unsafe_allow_html=True)
    
    # Sidebar for file upload
    with st.sidebar:
        st.markdown('<h2 class="sidebar-header">📁 Upload Excel File</h2>', 
                   unsafe_allow_html=True)
        uploaded_file = st.file_uploader(
            "Choose an XLSX file from Screener.in", 
            type="xlsx",
            help="Upload financial data Excel file from Screener.in"
        )
        
        if uploaded_file:
            st.success("File uploaded successfully!")
            st.info("Processing data and generating visualizations...")
    
    # Main content area
    if uploaded_file is not None:
        # Load and process data
        df, error = load_data(uploaded_file)
        
        if error:
            st.error(f"Error loading file: {error}")
            return
        
        if df is not None and not df.empty:
            # Display basic file info
            st.success(f"✅ Successfully loaded data with {df.shape[0]} rows and {df.shape[1]} columns")
            
            # Identify financial metrics
            financial_columns, numeric_columns = identify_financial_metrics(df)
            
            if not financial_columns:
                st.warning("No financial metrics found in the uploaded file. Showing all numeric columns.")
                financial_columns = numeric_columns
            
            # Display data preview
            with st.expander("📋 Data Preview"):
                st.dataframe(df.head())
                st.write(f"**Financial Metrics Identified:** {', '.join(financial_columns)}")
            
            # Generate visualizations
            tab1, tab2, tab3 = st.tabs(["📈 Trend Analysis", "🔍 Comparative Analysis", "📊 Metrics Dashboard"])
            
            with tab1:
                trend_charts = create_trend_analysis(df, financial_columns)
                if trend_charts:
                    for chart in trend_charts:
                        st.plotly_chart(chart, use_container_width=True)
                else:
                    st.info("No date column found for trend analysis.")
            
            with tab2:
                comparative_charts = create_comparative_analysis(df, financial_columns)
                if comparative_charts:
                    for chart in comparative_charts:
                        st.plotly_chart(chart, use_container_width=True)
                else:
                    st.info("Need at least 2 financial metrics for comparative analysis.")
            
            with tab3:
                metric_charts = create_metric_dashboard(df, financial_columns)
                if metric_charts:
                    for chart in metric_charts:
                        st.plotly_chart(chart, use_container_width=True)
                else:
                    st.info("No financial metrics available for dashboard.")
            
            # Download processed data
            csv = df.to_csv(index=False)
            st.download_button(
                label="📥 Download Processed Data",
                data=csv,
                file_name="processed_financial_data.csv",
                mime="text/csv"
            )
        else:
            st.error("The uploaded file appears to be empty or could not be processed.")
    else:
        # Welcome message and instructions
        st.info("""
        ## Welcome to the Stock Analysis Dashboard!
        
        **To get started:**
        1. 📁 Upload an Excel file (.xlsx) containing financial data from Screener.in
        2. 📊 The tool will automatically identify financial metrics
        3. 📈 View interactive visualizations including:
           - Trend analysis charts
           - Comparative financial ratios
           - Fundamental metric dashboards
        4. 📥 Download processed data for further analysis
        
        **Supported Data:**
        - Company fundamentals
        - Financial ratios
        - Historical performance data
        - Any Screener.in export format
        """)

if __name__ == "__main__":
    main()