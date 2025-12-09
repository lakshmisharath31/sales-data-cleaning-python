# 🧹 Sales Data Cleaning with Python & Pandas

A beginner-friendly yet professional data cleaning project demonstrating how to transform messy sales data into a clean, structured dataset using **Python** and **Pandas**.  
This project is suitable for Upwork clients, data engineering portfolios, and practice for real-world data preprocessing tasks.

---

## 📊 Project Overview

Raw sales data often contains:

- Missing or inconsistent prices  
- Blank or invalid dates  
- Duplicate records  
- Unstructured formats  
- Missing calculated fields  

This project cleans and standardizes a sales dataset through a reproducible Python script.  
The final output is a clean dataset ready for analysis, reporting, or downstream processing.

---

## 🧠 Cleaning Steps Performed

The Python script (`src/clean_sales.py`) performs the following transformations:

1. **Remove duplicate rows**  
2. **Fill missing prices** using *average price per product*  
3. **Convert all dates** into ISO format (`YYYY-MM-DD`)  
4. **Replace blank or invalid dates** with the most common date in the dataset  
5. **Create a new `total` column**  
6. **Sort records** by highest revenue  
7. **Export cleaned dataset** as `cleaned_sales.csv`

---

## 📁 Project Structure

```
sales_data_cleaning_python/
│
├── data/
│   ├── sales.csv
│   └── cleaned_sales.csv
│
├── src/
│   └── clean_sales.py
│
├── README.md
├── .gitignore
└── LICENSE
```

---

## 📦 Example Output

| order_id | product | quantity | price | date       | region | total |
|----------|---------|----------|-------|------------|--------|-------|
| 105      | Jacket  | 1        | 80.0  | 2024-01-06 | South  | 80.0  |
| 103      | Shoes   | 1        | 50.0  | 2024-01-07 | East   | 50.0  |
| 108      | Hat     | 3        | 15.0  | 2024-01-09 | North  | 45.0  |

---

## 🚀 How to Run the Project

### 1️⃣ Create and activate a virtual environment
```sh
python3 -m venv venv
source venv/bin/activate   # On macOS/Linux
# venv\Scripts\activate    # On Windows
```

### 2️⃣ Install dependencies
```sh
pip install pandas
```

### 3️⃣ Run the cleaning script
```sh
python3 src/clean_sales.py
```

### 4️⃣ View the cleaned output
```sh
data/cleaned_sales.csv
```

---

## 🎯 Purpose of This Project

This project helps beginners and freelancers:

- Understand real-world data cleaning workflows  
- Build a strong data engineering portfolio  
- Prepare for Upwork data cleaning tasks  
- Demonstrate proficiency in Python & Pandas  
- Practice writing clean, reproducible code  

---

## 🛠 Technologies Used
- Python 3  
- Pandas  
- Virtual Environments  
- CSV Data Processing  

---

## 📜 License
This project is released under the **MIT License**.

---

## 👤 Author
**Lakshmi Sharath**  
GitHub: https://github.com/lakshmisharath31
