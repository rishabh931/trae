# 📊 Stock Analysis Dashboard

A powerful web-based tool for analyzing financial data from Screener.in Excel files. Automatically processes uploaded data and generates comprehensive visualizations including trend analysis, comparative ratios, and fundamental metrics.

## ✨ Features

- **📁 Easy File Upload**: Drag-and-drop Excel file upload interface
- **🤖 Automatic Data Processing**: Intelligent financial metric detection
- **📈 Multiple Visualization Types**:
  - Trend analysis charts with time series data
  - Comparative financial ratio analysis
  - Correlation matrices and pair plots
  - Metric distribution and summary statistics
- **🎨 Interactive Dashboard**: Plotly-powered interactive charts
- **📱 Responsive Design**: Works on desktop and mobile devices
- **📥 Data Export**: Download processed data for further analysis

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### Installation

1. **Clone or download this project**
   ```bash
   cd c:\Users\Aarohi\Desktop\qqqqq
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   - The application will automatically open at `http://localhost:8501`
   - If not, manually navigate to the URL shown in the terminal

## 📋 Usage Guide

### 1. Prepare Your Data
- Export financial data from [Screener.in](https://www.screener.in/) as Excel (.xlsx) format
- Ensure your data includes financial metrics like revenue, profit, ratios, etc.
- The tool automatically detects date columns and financial metrics

### 2. Upload Your File
- Click "Browse files" or drag-and-drop your Excel file
- Supported formats: .xlsx (Excel Workbook)
- File size limit: Typically handles files up to 200MB

### 3. Explore Visualizations

The dashboard provides three main analysis tabs:

#### 📈 Trend Analysis Tab
- Shows time-based trends of financial metrics
- Requires at least one date column in your data
- Interactive line charts with hover details

#### 🔍 Comparative Analysis Tab
- Correlation matrix heatmap of financial metrics
- Pair plots showing relationships between metrics
- Requires at least 2 financial metrics

#### 📊 Metrics Dashboard Tab
- Summary statistics and average values
- Distribution histograms with box plots
- Quick overview of key financial indicators

### 4. Download Processed Data
- Click the "Download Processed Data" button
- Get cleaned CSV format of your uploaded data
- Use for further analysis in other tools

## 🎯 Supported Data Formats

The tool automatically detects and processes:

### Financial Metrics
- Revenue, Sales, Profit metrics
- Income statement items
- Balance sheet items
- Financial ratios
- Growth metrics
- Valuation ratios

### Data Types
- Numeric data (integers, decimals)
- Date/time columns
- Text descriptions (for context)

## 🔧 Technical Details

### Built With
- **Streamlit**: Web application framework
- **Pandas**: Data processing and manipulation
- **Plotly**: Interactive visualizations
- **OpenPyXL**: Excel file handling
- **NumPy**: Numerical computations

### Architecture
```
app.py (Main Application)
├── Data Loading & Preprocessing
├── Financial Metric Detection
├── Visualization Generation
│   ├── Trend Analysis
│   ├── Comparative Analysis
│   └── Metrics Dashboard
└── User Interface Components
```

## 🐛 Troubleshooting

### Common Issues

1. **"No financial metrics found"**
   - Ensure your Excel file contains numeric financial data
   - Check that column names include financial terms (revenue, profit, etc.)

2. **File upload errors**
   - Verify the file is in .xlsx format
   - Check file size (try with smaller files first)

3. **Visualization issues**
   - Ensure you have sufficient data points
   - Check for missing or invalid values

### Performance Tips
- For large files (>50MB), consider preprocessing data
- Close other browser tabs to improve performance
- Use the download feature for further analysis in specialized tools

## 📊 Example Use Cases

1. **Quarterly Performance Analysis**
   - Upload quarterly financial statements
   - Track revenue and profit trends
   - Compare ratios across quarters

2. **Company Comparison**
   - Upload data for multiple companies
   - Use comparative analysis to benchmark performance
   - Identify relative strengths and weaknesses

3. **Investment Research**
   - Analyze historical financial data
   - Identify trends and patterns
   - Support investment decision making

## 🔮 Future Enhancements

Planned features:
- [ ] Advanced financial ratio calculations
- [ ] Sector-specific analysis templates
- [ ] PDF report generation
- [ ] Custom visualization templates
- [ ] API integration with financial databases
- [ ] Real-time data updates

## 🤝 Contributing

Contributions are welcome! Please feel free to:
1. Report bugs and issues
2. Suggest new features
3. Submit pull requests
4. Improve documentation

## 📄 License

This project is open source and available under the MIT License.

## 📞 Support

For questions and support:
1. Check the troubleshooting section above
2. Review the Streamlit documentation
3. Create an issue in the project repository

---

**Happy Analyzing! 📈✨**