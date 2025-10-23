# 🧾 Sales Data Analysis

A complete end-to-end **data cleaning and analysis pipeline** built with **Python** and **Pandas**.  
This project demonstrates the process of cleaning messy sales data, summarizing insights, logging key steps, and visualizing the results — all with modular and maintainable code.

---

## 🧠 Features
- **Automatic data cleaning**: Handles missing values, incorrect data types, and formatting errors.  
- **Logging system**: Tracks cleaning and analysis progress in `outputs/log/`.  
- **Sales summary**: Computes total sales, average order value, and top-selling products.  
- **Visualization**: Generates sales charts in `outputs/chart/`.  
- **Report output**: Saves a text summary of key metrics in `outputs/summary/`.

---

```## 🗂️ Project Structure
Sales analysis/
│
├── cleaner/ # Functions and scripts for data cleaning
│
├── main/ # Main analysis scripts
│
├── generate_clean_sales.py # Utility to generate clean datasets (for testing)
│
├── mess_up_sales.py # Utility to create intentionally messy datasets
│
├── notebook/
│ └── sales_eda.ipynb
│
├── data/
│ ├── raw_sales/ # Original messy data (input)
│ └── cleaned_sales/ # Cleaned output data
│
├── outputs/
│ ├── log/ # Log files
│ ├── chart/ # Generated plots
│ └── summary/ # Text summaries of analysis
│
└── README.md```

---

## 🚀 How to Run

### 1️⃣ Install Dependencies
Make sure you have **Python 3.10+** installed.  
Then, install required libraries:
```bash
pip install pandas matplotlib

2️⃣ Run the Project
From the project root:
bash
Copy code
python main/main.py

3️⃣ View Outputs
Cleaned CSV → data/cleaned_sales/

Log file → outputs/log/

Summary report → outputs/summary/

Sales chart → outputs/chart/chart.png

📊 Example Output
initially missing: 149
finally missing: 20
fixed values: 129
Total Sale: 27796.5$
Total transactions: 500
Average order value: 55.593$
Unique products: ['laptop', 'desk', 'monitor', ...]
Top selling products:
 chair     3875.5
 laptop    3806.5
 mouse     3474.0
 cable     3386.0
 desk      3303.0

🧩 Technologies Used
Python 3

Pandas for data manipulation

Matplotlib for visualization

Logging for tracking the workflow

JSON / CSV for data storage

💡 Future Improvements
Add date-based and regional analysis

Export charts automatically to PDF

Integrate Jupyter notebooks for exploratory analysis

🧑‍💻 Author
Iftekhar Abdullah
Built as part of the journey toward professional data analysis and machine learning.