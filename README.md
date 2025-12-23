☕ Cafe Sales Data Recovery & Analysis

🚀 Project Overview

This project focuses on Data Engineering and Recovery. I was tasked with analyzing a raw sales log of 10,000 transactions that suffered from severe data corruption (40% missing values).

Instead of deleting the corrupted rows, I built a Python pipeline to mathematically recover the lost data, preserving valuable revenue insights for the business.

View the Interactive Dashboard: <img width="1400" height="783" alt="image" src="https://github.com/user-attachments/assets/c2163030-52af-4be4-ad23-810da4e5efc4" />


📉 The Challenge

The dataset (dirty_cafe_sales.csv) contained the following errors:

Missing Financials: Total Spent, Quantity, and Price columns had random gaps.

Corrupted Text: Item and Payment Method columns contained "ERROR", "UNKNOWN", and "nan".

Ambiguous Dates: Transaction dates were mixed with text errors.

🛠️ The Solution

I developed a Python script using Pandas to implement a multi-stage cleaning pipeline:

The "Price Detective" Method: * Identified a 1-to-1 relationship between Price and Item (e.g., $1.00 is always a Cookie).

Used this logic to reverse-engineer missing Item names based on the price.

Algebraic Imputation:

Leveraged the business logic formula:

$$Total Spent = Quantity \times Price$$

Missing Total? Calculated as $Quantity \times Price$.

Missing Quantity? Calculated as $Total \div Price$.

Standardization:

Unified "ERROR", "nan", and "UNKNOWN" values into clean categorical labels for analysis.

📊 The Results

Recovery Rate: 96% of the original data was saved.

Transactions Saved: ~400 sales records that would have otherwise been deleted.

Output: A "Gold Standard" clean dataset ready for Power BI visualization.

💻 Technologies Used

Python: Pandas, NumPy

Power BI: DAX, Data Visualization

Techniques: Data Imputation, Type Casting, Outlier Detection

📂 How to Run

Clone this repo.

Install requirements: pip install pandas numpy


Run the script: python cafe_data_cleaning.py

