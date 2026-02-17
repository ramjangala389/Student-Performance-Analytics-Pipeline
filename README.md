## 🚀 Overview
This project implements an end-to-end data analytics pipeline that processes raw student performance data, stores structured data in a relational database, and generates interactive visual insights through a business-style dashboard.

The pipeline demonstrates core data engineering and analytics concepts including data ingestion, transformation, storage, querying, and visualization.

---

## 🧩 Project Architecture

**Data Source → Python Processing → MySQL Database → Power BI Dashboard**

### 1️⃣ Data Ingestion  
- Imported structured CSV dataset  
- Standardized column names  
- Handled missing values  

### 2️⃣ Data Transformation  
- Created derived metric: **average score**  
- Categorized student performance levels  
- Generated structured dataset for analytics  

### 3️⃣ Data Storage  
- Designed relational schema in MySQL  
- Uploaded processed dataset into database  
- Enabled SQL-based analytics  

### 4️⃣ Data Visualization  
- Built interactive Power BI dashboard  
- Generated insights on performance distribution and trends  

---

## 🛠 Technologies Used

### Data Processing  
- Python  
- Pandas  

### Database  
- MySQL  

### Visualization  
- Power BI  

### Tools  
- Git  
- VS Code  

---

## 📈 Key Analytics Insights
- Distribution of student performance categories  
- Average score comparison across demographic groups  
- Impact of test preparation on performance  
- Subject-wise score trends  

---

## 📁 Project Structure
```
data-analytics-pipeline/
│
├── data/
│     └── students.csv
│
├── output/
│     ├── cleaned_data.csv
│     ├── insights.txt
│     ├── dashboard.png
│     └── charts/
│
├── main.py
├── upload_to_mysql.py
└── README.md

```
---

## ⚙️ How to Run the Project

### Step 1 — Install dependencies
pip install pandas matplotlib mysql-connector-python


### Step 2 — Run data processing pipeline
python main.py


### Step 3 — Upload processed data to MySQL
python upload_to_mysql.py


### Step 4 — Visualize data
Connect Power BI to MySQL database and build dashboard.

---

## 🎯 Learning Outcomes
This project demonstrates:

- Structured data processing workflow  
- Feature engineering and transformation  
- Relational database integration  
- SQL-based analytics  
- Data visualization for decision support  
- End-to-end analytics pipeline design  

---

## 📌 Future Improvements
- Automate pipeline execution  
- Deploy dashboard for web access  
- Add real-time data ingestion  
- Integrate cloud data storage  
