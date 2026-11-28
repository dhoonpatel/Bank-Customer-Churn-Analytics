
import pandas as pd

# Load dataset
df = pd.read_csv("data/BankChurn.csv")

print("===== DATASET INFORMATION =====")
print("Shape:", df.shape)

print("\n===== COLUMN NAMES =====")
print(df.columns.tolist())

print("\n===== DATA TYPES =====")
print(df.dtypes)

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== DUPLICATE ROWS =====")
print(df.duplicated().sum())

print("\n===== CHURN DISTRIBUTION =====")
print(df["Exited"].value_counts())

print("\n===== STATISTICAL SUMMARY =====")
print(df.describe())

print("\n===== GEOGRAPHY-WISE CUSTOMER ANALYSIS =====")

geo_analysis = df.groupby("Geography").agg(
    Total_Customers=("CustomerId", "count"),
    Churned_Customers=("Exited", "sum"),
    Churn_Rate=("Exited", "mean")
)

geo_analysis["Churn_Rate"] = (
    geo_analysis["Churn_Rate"] * 100
).round(2)

print(geo_analysis)
print("\n===== AGE-WISE CUSTOMER ANALYSIS =====")

df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[0, 25, 35, 45, 55, 100],
    labels=["18-25", "26-35", "36-45", "46-55", "55+"]
)

age_analysis = df.groupby("Age_Group", observed=False).agg(
    Total_Customers=("CustomerId", "count"),
    Churned_Customers=("Exited", "sum"),
    Churn_Rate=("Exited", "mean")
)

age_analysis["Churn_Rate"] = (
    age_analysis["Churn_Rate"] * 100
).round(2)

print(age_analysis)
print("\n===== TENURE-WISE CUSTOMER ANALYSIS =====")

tenure_analysis = df.groupby("Tenure").agg(
    Total_Customers=("CustomerId", "count"),
    Churned_Customers=("Exited", "sum"),
    Churn_Rate=("Exited", "mean")
)

tenure_analysis["Churn_Rate"] = (
    tenure_analysis["Churn_Rate"] * 100
).round(2)

print(tenure_analysis)
print("\n===== FINANCIAL ANALYSIS =====")

financial_analysis = df.groupby("Exited").agg(
    Total_Customers=("CustomerId", "count"),
    Average_Balance=("Balance", "mean"),
    Average_Salary=("EstimatedSalary", "mean"),
    Average_Credit_Score=("CreditScore", "mean")
)

financial_analysis.index = ["Retained", "Churned"]

print(financial_analysis.round(2))
print("\n===== CUSTOMER ACTIVITY ANALYSIS =====")

activity_analysis = df.groupby("IsActiveMember").agg(
    Total_Customers=("CustomerId", "count"),
    Churned_Customers=("Exited", "sum"),
    Churn_Rate=("Exited", "mean")
)

activity_analysis["Churn_Rate"] = (
    activity_analysis["Churn_Rate"] * 100
).round(2)

activity_analysis.index = ["Inactive", "Active"]

print(activity_analysis.to_string())
print("\n===== HIGH-VALUE CUSTOMER ANALYSIS =====")

balance_limit = df["Balance"].quantile(0.75)

high_value = df[df["Balance"] >= balance_limit]

high_value_analysis = pd.DataFrame({
    "Total_Customers": [len(high_value)],
    "Churned_Customers": [high_value["Exited"].sum()],
    "Churn_Rate": [high_value["Exited"].mean() * 100]
})

print("High-value balance threshold:", round(balance_limit, 2))
print(high_value_analysis.round(2).to_string(index=False))
print("\n===== DETAILED FINANCIAL COMPARISON =====")

print(
    df.groupby("Exited").agg(
        Total_Customers=("CustomerId", "count"),
        Average_Balance=("Balance", "mean"),
        Average_Salary=("EstimatedSalary", "mean"),
        Average_Credit_Score=("CreditScore", "mean")
    ).round(2).to_string()
)