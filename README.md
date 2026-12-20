# CodeAlpha Data Visualization Project

## Project
Sales Performance Analysis & Interactive Dashboard

## Internship Task
CodeAlpha Data Analytics Internship — Task 3: Data Visualization

## Tools
- Python
- Pandas
- Matplotlib
- Seaborn
- Streamlit
- VS Code

## Dataset
`dataset/sales_data.csv` is a sample dataset generated for this learning project. It contains 500 sales records from 2025.

## Setup in VS Code
1. Install Python 3.
2. Open this project folder in VS Code.
3. Open Terminal > New Terminal.
4. Create a virtual environment:
   - Windows: `py -m venv .venv`
   - macOS/Linux: `python3 -m venv .venv`
5. Activate it:
   - Windows PowerShell: `.venv\Scripts\Activate.ps1`
   - Windows Command Prompt: `.venv\Scripts\activate.bat`
   - macOS/Linux: `source .venv/bin/activate`
6. Install packages: `python -m pip install -r requirements.txt`
7. Run dashboard: `python -m streamlit run app.py`
8. The dashboard opens in your browser. If not, open the Local URL shown in the terminal.

## Visualizations
- Monthly sales trend
- Category-wise sales
- Region-wise sales share
- Top 10 products
- Sales vs profit scatter plot
- KPI summary and business insights

## Important
This is a sample dataset for practice. If CodeAlpha has supplied an official dataset, replace `dataset/sales_data.csv` with that dataset and update column names in `app.py` if necessary.
