import pandas as pd
import os
import matplotlib.pyplot as plt

def load_and_preprocess_data():
    df = pd.read_csv("bank_churn_data.csv")
    print("Initial Data Shape:", df.shape)

    # Handle missing values (if any, though mock data has none)
    df = df.dropna()

    # Drop duplicates
    df = df.drop_duplicates()

    print("Data Shape after cleaning:", df.shape)
    
    return df

def generate_eda_plots(df):
    os.makedirs("plots", exist_ok=True)
    
    # 1. Age Distribution by Churn
    plt.figure(figsize=(8, 6))
    df[df["Churn Status"] == "Yes"]["Age"].plot(kind="hist", alpha=0.5, label="Churn=Yes", bins=20)
    df[df["Churn Status"] == "No"]["Age"].plot(kind="hist", alpha=0.5, label="Churn=No", bins=20)
    plt.legend()
    plt.title("Age Distribution by Churn Status")
    plt.xlabel("Age")
    plt.ylabel("Frequency")
    plt.savefig("plots/age_distribution.png", bbox_inches='tight')
    plt.close()

    # 2. Balance vs. Churn
    fig, ax = plt.subplots(figsize=(8, 6))
    df.boxplot(column="Account Balance", by="Churn Status", grid=False, ax=ax)
    plt.title("Account Balance vs. Churn")
    plt.suptitle("") # Remove default pandas title
    plt.ylabel("Balance")
    plt.savefig("plots/balance_vs_churn.png", bbox_inches='tight')
    plt.close()

    # 3. Product Usage vs. Churn
    fig, ax = plt.subplots(figsize=(8, 6))
    product_churn = df.groupby(["Number of Products", "Churn Status"]).size().unstack()
    product_churn.plot(kind="bar", stacked=False, ax=ax)
    plt.title("Product Usage vs. Churn")
    plt.ylabel("Count")
    plt.savefig("plots/product_usage_vs_churn.png", bbox_inches='tight')
    plt.close('all')

    print("EDA plots generated and saved to /plots directory.")

def get_encoded_data(df):
    # Encode categorical variables: Gender, Geography, Churn Status
    df_encoded = df.copy()
    df_encoded["Churn Status"] = df_encoded["Churn Status"].map({"Yes": 1, "No": 0})
    df_encoded = pd.get_dummies(df_encoded, columns=["Gender", "Geography"], drop_first=True)
    
    # Drop Customer ID
    df_encoded = df_encoded.drop(columns=["Customer ID"])
    return df_encoded

if __name__ == "__main__":
    df = load_and_preprocess_data()
    generate_eda_plots(df)
    
    df_encoded = get_encoded_data(df)
    df_encoded.to_csv("bank_churn_data_encoded.csv", index=False)
    print("Preprocessed and encoded data saved: bank_churn_data_encoded.csv")
