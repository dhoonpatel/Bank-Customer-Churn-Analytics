
# 🏦 Bank Customer Churn Analytics

## Customer Segmentation & Churn Pattern Analytics in European Banking

### 📌 Project Overview

Bank Customer Churn Analytics is a data analytics project designed to analyze customer behavior, identify churn patterns, and understand the factors associated with customer attrition in the European banking sector.

The project uses customer data to explore demographic, geographical, financial, and engagement-related patterns. It presents the findings through an interactive Streamlit dashboard.

### 🎯 Project Objectives

- Analyze customer retention and churn patterns.
- Identify geographical regions with higher churn rates.
- Study churn behavior across different age groups.
- Analyze the relationship between customer tenure and churn.
- Compare financial characteristics of retained and churned customers.
- Identify high-value customers and analyze their churn behavior.
- Provide an interactive customer exploration interface.

### 📊 Dataset Information

- Dataset: Bank Customer Churn Dataset
- Total Records: 10,000
- Total Columns: 14
- Target Variable: `Exited`

Target variable interpretation:

- `0` = Retained Customer
- `1` = Churned Customer

Dataset columns include:

- CustomerId
- CreditScore
- Geography
- Gender
- Age
- Tenure
- Balance
- NumOfProducts
- HasCrCard
- IsActiveMember
- EstimatedSalary
- Exited

### 🔍 Data Analysis

The project includes:

1. Dataset structure and data type analysis.
2. Missing value verification.
3. Duplicate record verification.
4. Overall customer churn distribution.
5. Geography-wise customer analysis.
6. Age-group-wise churn analysis.
7. Tenure-wise churn analysis.
8. Financial comparison of retained and churned customers.
9. Customer activity analysis.
10. High-value customer analysis.

### 📈 Dashboard Features

The interactive dashboard contains the following sections:

| Section | Description |
|---|---|
| Overview | Overall banking customer performance and churn summary |
| Geography | Customer distribution and churn by country |
| Age | Age-group customer segmentation and churn patterns |
| Tenure | Customer tenure and retention analysis |
| Financial | Balance, salary, and credit score comparison |
| High-Value Customers | Analysis of high-balance customers |
| Customer Explorer | Interactive customer-level data exploration |

### 🛠️ Technologies Used

- Python
- Pandas
- Streamlit
- Plotly
- Data Visualization
- Exploratory Data Analysis (EDA)

### 📁 Project Structure

```text
Bank-Customer-Churn-Analytics/
│
├── data/
│   └── BankChurn.csv
│
├── app.py
├── analysis.py
├── requirements.txt
└── README.md
```

### ⚙️ Installation and Setup

**Step 1: Clone the repository**

```bash
git clone https://github.com/YOUR-USERNAME/Bank-Customer-Churn-Analytics.git
```

**Step 2: Navigate to the project folder**

```bash
cd Bank-Customer-Churn-Analytics
```

**Step 3: Create a virtual environment**

```bash
py -m venv .venv
```

**Step 4: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 5: Run the analysis**

```bash
python analysis.py
```

**Step 6: Launch the Streamlit dashboard**

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal to access the dashboard.

### 📌 Key Dataset Findings

Based on the current dataset analysis:

- Total customers: 10,000
- Retained customers: 7,963
- Churned customers: 2,037
- Overall churn rate: 20.37%
- Germany has the highest geographical churn rate at 32.44%.
- The 46–55 age group has the highest churn rate at 50.57%.
- Inactive customers have a higher churn rate (26.85%) than active customers (14.27%).

These findings describe patterns in the available dataset and do not establish the causes of customer churn.

### 💡 Expected Outcome

The project provides an interactive analytical platform to understand customer segmentation and churn patterns.

It can help banking analysts identify customer groups with comparatively higher churn rates and support data-driven customer retention strategies.

### 👩‍💻 Author

**Dhoon Patel**

Project: Customer Segmentation & Churn Pattern Analytics in European Banking
