🧾 Sales Data Analysis — Exploratory Data (EDA)

This notebook performs an Exploratory Data Analysis (EDA) on the cleaned sales dataset from the Sales Data Analysis project.
It helps visualize sales performance, detect trends, and verify data quality before deeper modeling or reporting.

📁 Project Context

This notebook is a continuation of the main Sales Data Analysis workflow:

Data Cleaning → performed by sales_cleaner.py

Data Analysis & Visualization → performed by main.py

Exploratory Data Analysis (EDA) → performed in sales_eda.ipynb

⚙️ How to Run

Open VS Code (or Jupyter Notebook)

Navigate to the project root folder

Launch Jupyter and open the notebook:

jupyter notebook


or directly in VS Code via the Jupyter extension.

Run all cells in order (Shift + Enter for each).

📊 Notebook Contents
Section	Description
1. Importing Libraries	Loads required Python packages (pandas, matplotlib)
2. Loading Data	Reads the cleaned dataset (cleaned_sales.csv)
3. Data Overview	Inspects structure, data types, and missing values
4. Missing Value Visualization	Displays bar chart of missing data per column
5. Monthly Sales Trends	Converts date columns to datetime and visualizes monthly totals
6. Insights Summary	Highlights top-performing products and sales distribution
🧩 Key Insights

Cleaned data is consistent and well-formatted.

Sales show clear monthly patterns and product performance differences.

Dataset is ready for advanced visualization or machine learning steps.