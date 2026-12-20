<h1 align="center">📊 Sales Performance Analysis & Interactive Dashboard</h1>

<p align="center">
<strong>CodeAlpha Data Analytics Internship</strong>
<br>
<b>Task 3 – Data Visualization</b>
</p>

<p align="center">
<img src="https://img.shields.io/badge/Python-3.x-blue?logo=python">
<img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas">
<img src="https://img.shields.io/badge/Matplotlib-Visualization-orange">
<img src="https://img.shields.io/badge/Seaborn-Visualization-4C72B0">
<img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit">
</p>

<hr>

<h1>📌 1. Project Overview</h1>

The <strong>Sales Performance Analysis & Interactive Dashboard</strong> is a Python-based data visualization project developed as part of the <strong>CodeAlpha Data Analytics Internship</strong>.

The project transforms raw sales data into meaningful business insights through data analysis, graphical visualizations, and an interactive Streamlit dashboard.

<mark><strong>Project Goal: Transform raw sales data into meaningful business insights.</strong></mark>

<h1>🎯 2. Project Objectives</h1>

<strong>Sales Analysis:</strong> Analyze sales data using Python.
<strong>Trend Analysis:</strong> Identify monthly sales trends.
<strong>Category Analysis:</strong> Compare product categories.
<strong>Regional Analysis:</strong> Understand regional sales performance.
<strong>Product Analysis:</strong> Identify the top 10 products.
<strong>Profit Analysis:</strong> Examine sales and profit relationships.
<strong>Dashboard Development:</strong> Create an interactive dashboard.

<h1>🛠️ 3. Technologies & Tools Used</h1>

<table>
<tr>
<th>Sr. No.</th>
<th>Technology / Tool</th>
<th>Purpose</th>
</tr>
<tr><td>1</td><td><strong>Python</strong></td><td>Core programming language</td></tr>
<tr><td>2</td><td><strong>Pandas</strong></td><td>Data cleaning and analysis</td></tr>
<tr><td>3</td><td><strong>NumPy</strong></td><td>Numerical calculations</td></tr>
<tr><td>4</td><td><strong>Matplotlib</strong></td><td>Creating charts and graphs</td></tr>
<tr><td>5</td><td><strong>Seaborn</strong></td><td>Statistical data visualization</td></tr>
<tr><td>6</td><td><strong>Streamlit</strong></td><td>Interactive dashboard development</td></tr>
<tr><td>7</td><td><strong>VS Code</strong></td><td>Code development and execution</td></tr>
<tr><td>8</td><td><strong>Git & GitHub</strong></td><td>Version control and project hosting</td></tr>
</table>

<h1>📂 4. Project Structure</h1>

<pre>
CodeAlpha_DataVisualization/
│
├── dataset/
│ └── sales_data.csv
│
├── outputs/
│ ├── monthly_sales.png
│ ├── category_sales.png
│ ├── region_sales.png
│ ├── top_products.png
│ ├── sales_profit.png
│ └── monthly_sales_profit.png
│
├── app.py
├── requirements.txt
└── README.md
</pre>

<h2>📄 File Description</h2>

<table>
<tr><th>File Name</th><th>Description</th></tr>
<tr><td><code>sales_data.csv</code></td><td>Sample sales dataset</td></tr>
<tr><td><code>monthly_sales.png</code></td><td>Monthly sales trend graph</td></tr>
<tr><td><code>category_sales.png</code></td><td>Category-wise sales graph</td></tr>
<tr><td><code>region_sales.png</code></td><td>Regional sales distribution graph</td></tr>
<tr><td><code>top_products.png</code></td><td>Top 10 products graph</td></tr>
<tr><td><code>sales_profit.png</code></td><td>Sales vs profit graph</td></tr>
<tr><td><code>monthly_sales_profit.png</code></td><td>Monthly sales and profit graph</td></tr>
<tr><td><code>app.py</code></td><td>Main dashboard application</td></tr>
<tr><td><code>requirements.txt</code></td><td>Required Python libraries</td></tr>
<tr><td><code>README.md</code></td><td>Project documentation</td></tr>
</table>

<h1>📊 5. Dataset Description</h1>

<mark><strong>Dataset Name: sales_data.csv</strong></mark>

<table>
<tr><th>Dataset Information</th><th>Details</th></tr>
<tr><td><strong>Total Records</strong></td><td>500 sales records</td></tr>
<tr><td><strong>Time Period</strong></td><td>January–December 2025</td></tr>
<tr><td><strong>Categories</strong></td><td>Technology, Furniture, Office Supplies, Accessories</td></tr>
<tr><td><strong>Regions</strong></td><td>North, South, East, West</td></tr>
</table>

<h2>Dataset Columns</h2>

<table>
<tr><th>Column</th><th>Description</th></tr>
<tr><td><code>Order_ID</code></td><td>Unique order identification</td></tr>
<tr><td><code>Order_Date</code></td><td>Date of the order</td></tr>
<tr><td><code>Product</code></td><td>Product name</td></tr>
<tr><td><code>Category</code></td><td>Product category</td></tr>
<tr><td><code>Region</code></td><td>Sales region</td></tr>
<tr><td><code>Quantity</code></td><td>Number of products sold</td></tr>
<tr><td><code>Unit_Price</code></td><td>Price per product</td></tr>
<tr><td><code>Sales</code></td><td>Total sales amount</td></tr>
<tr><td><code>Profit</code></td><td>Profit earned</td></tr>
</table>

<mark><strong>Note:</strong></mark> This sample dataset is generated for educational purposes and does not represent actual company sales.

<h1>📈 6. Graphs & Data Visualizations</h1>

The project includes <strong>six important data visualizations</strong> to analyze different aspects of sales performance.

<h2>📅 1. Monthly Sales Trend – Line Chart</h2>

<strong>Purpose:</strong> Identify monthly sales trends and fluctuations.

<strong>X-axis:</strong> Month | <strong>Y-axis:</strong> Total Sales

<p align="center">
<img src="outputs/monthly_sales.png" alt="Monthly Sales Trend" width="800">
<br>
<strong>Figure 1: Monthly Sales Trend</strong>
</p>

<p align="center">
<a href="outputs/monthly_sales.png">View Monthly Sales Graph</a>
</p>

<h2>📦 2. Category-wise Sales – Bar Chart</h2>

<strong>Purpose:</strong> Compare sales performance across product categories.

<strong>X-axis:</strong> Product Category | <strong>Y-axis:</strong> Total Sales

<p align="center">
<img src="outputs/category_sales.png" alt="Category-wise Sales" width="800">
<br>
<strong>Figure 2: Category-wise Sales</strong>
</p>

<p align="center">
<a href="outputs/category_sales.png">View Category Sales Graph</a>
</p>

<h2>🌍 3. Region-wise Sales Distribution – Pie Chart</h2>

<strong>Purpose:</strong> Understand the percentage contribution of each region.

<strong>Regions:</strong> North, South, East, West

<p align="center">
<img src="outputs/region_sales.png" alt="Region-wise Sales" width="650">
<br>
<strong>Figure 3: Region-wise Sales Distribution</strong>
</p>

<p align="center">
<a href="outputs/region_sales.png">View Region Sales Graph</a>
</p>

<h2>🏆 4. Top 10 Products – Horizontal Bar Chart</h2>

<strong>Purpose:</strong> Identify the ten products generating the highest sales.

<strong>X-axis:</strong> Total Sales | <strong>Y-axis:</strong> Product Name

<p align="center">
<img src="outputs/top_products.png" alt="Top 10 Products" width="800">
<br>
<strong>Figure 4: Top 10 Products</strong>
</p>

<p align="center">
<a href="outputs/top_products.png">View Top 10 Products Graph</a>
</p>

<h2>💰 5. Sales vs Profit – Scatter Plot</h2>

<strong>Purpose:</strong> Analyze the relationship between sales revenue and profit.

<strong>X-axis:</strong> Sales | <strong>Y-axis:</strong> Profit

<p align="center">
<img src="outputs/sales_profit.png" alt="Sales vs Profit" width="800">
<br>
<strong>Figure 5: Sales vs Profit</strong>
</p>

<p align="center">
<a href="outputs/sales_profit.png">View Sales vs Profit Graph</a>
</p>

<h2>📊 6. Monthly Sales vs Profit – Grouped Bar Chart</h2>

<strong>Purpose:</strong> Compare monthly sales revenue and profitability.

<strong>X-axis:</strong> Month | <strong>Y-axis:</strong> Amount

<p align="center">
<img src="outputs/monthly_sales_profit.png" alt="Monthly Sales vs Profit" width="800">
<br>
<strong>Figure 6: Monthly Sales vs Profit</strong>
</p>

<p align="center">
<a href="outputs/monthly_sales_profit.png">View Monthly Sales vs Profit Graph</a>
</p>

<h1>⭐ 7. Key Performance Indicators (KPIs)</h1>

<table>
<tr><th>Sr. No.</th><th>KPI</th><th>Description</th></tr>
<tr><td>1</td><td><strong>Total Sales</strong></td><td>Overall sales revenue</td></tr>
<tr><td>2</td><td><strong>Total Profit</strong></td><td>Total profit generated</td></tr>
<tr><td>3</td><td><strong>Total Orders</strong></td><td>Number of unique orders</td></tr>
<tr><td>4</td><td><strong>Quantity Sold</strong></td><td>Total products sold</td></tr>
</table>

<h1>⚙️ 8. Interactive Dashboard Features</h1>

<strong>Region Filter:</strong> Select specific sales regions.

<strong>Category Filter:</strong> Filter sales by product category.

<strong>Dynamic KPI Cards:</strong> Display updated performance metrics.

<strong>Monthly Analysis:</strong> Explore monthly sales trends.

<strong>Category Analysis:</strong> Compare product categories.

<strong>Regional Analysis:</strong> Understand regional contributions.

<strong>Product Analysis:</strong> Identify top-selling products.

<strong>Profitability Analysis:</strong> Explore sales and profit relationships.

<strong>Data Table:</strong> View filtered sales records.

<strong>Business Insights:</strong> Understand important findings.

<h1>💻 9. Installation & Setup</h1>

Follow these steps to run the project on your local computer.

<h2>Step 1: Install Python</h2>

Download Python from:

<a href="https://www.python.org/downloads/">https://www.python.org/downloads/</a>

Verify installation:

<pre>
py --version
</pre>

<h2>Step 2: Open Project in VS Code</h2>

Open the <code>CodeAlpha_DataVisualization</code> folder in VS Code.

<h2>Step 3: Open Terminal</h2>

Select:

<pre>
Terminal → New Terminal
</pre>

<h2>Step 4: Create Virtual Environment</h2>

<pre>
py -m venv .venv
</pre>

<h2>Step 5: Activate Virtual Environment</h2>

<strong>Windows PowerShell:</strong>

<pre>
.\.venv\Scripts\Activate.ps1
</pre>

<strong>Windows CMD:</strong>

<pre>
.venv\Scripts\activate.bat
</pre>

<h2>Step 6: Install Dependencies</h2>

<pre>
python -m pip install -r requirements.txt
</pre>

<h2>Step 7: Run Dashboard</h2>

<pre>
python -m streamlit run app.py
</pre>

<p align="center">
<mark><strong>Dashboard URL: http://localhost:8501</strong></mark>
</p>

<h1>📦 10. Requirements</h1>

The project requires the following Python libraries:

<pre>
streamlit
pandas
numpy
matplotlib
seaborn
</pre>

All dependencies are listed in <code>requirements.txt</code>.

<h1>💡 11. Key Business Insights</h1>

<strong>Category Performance:</strong> Identify categories generating higher sales.

<strong>Regional Performance:</strong> Compare sales across different regions.

<strong>Monthly Trends:</strong> Understand sales fluctuations.

<strong>Product Performance:</strong> Identify high-revenue products.

<strong>Profitability:</strong> Analyze the relationship between sales and profit.

<h1>🎓 12. Learning Outcomes</h1>

1. Python programming.
2. Data manipulation using Pandas.
3. Numerical analysis using NumPy.
4. Data visualization using Matplotlib.
5. Statistical visualization using Seaborn.
6. Interactive dashboard development using Streamlit.
7. Business data interpretation.
8. GitHub project management.

<h1>🏁 13. Conclusion</h1>

The <strong>Sales Performance Analysis & Interactive Dashboard</strong> demonstrates how Python-based data visualization can transform raw sales information into meaningful business insights.

The project provides an interactive way to analyze sales trends, compare product performance, understand regional contributions, and evaluate profitability.

<mark><strong>Developed as part of the CodeAlpha Data Analytics Internship – Task 3: Data Visualization.</strong></mark>

<h1>🏢 14. Internship Information</h1>

<table>
  <tr><th>Detail</th><th>Information</th></tr>
  <tr><td><strong>Organization</strong></td><td>CodeAlpha</td></tr>
  <tr><td><strong>Internship Domain</strong></td><td>Data Analytics</td></tr>
  <tr><td><strong>Project Name</strong></td><td>Sales Performance Analysis & Interactive Dashboard</td></tr>
  <tr><td><strong>Task Number</strong></td><td>Task 3</td></tr>
  <tr><td><strong>Task Title</strong></td><td>Data Visualization</td></tr>
  <tr><td><strong>Website</strong></td><td><a href="https://www.codealpha.tech/">CodeAlpha</a></td></tr>
</table>


<p align="center">
  <strong>⭐ Thank you for visiting my project!</strong>
  <br>
  <b>Developed with Python as part of the CodeAlpha Internship.</b>
</p>
