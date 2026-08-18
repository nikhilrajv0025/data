import pandas as pd
import numpy as np

np.random.seed(42)

n_rows = 5000

customer_id = np.arange(1, n_rows + 1)
age = np.random.randint(18, 90, n_rows)
gender = np.random.choice(["Male", "Female"], n_rows)
geography = np.random.choice(["France", "Spain", "Germany"], n_rows)
balance = np.round(np.random.uniform(0, 250000, n_rows), 2)
credit_score = np.random.randint(300, 850, n_rows)
num_products = np.random.randint(1, 5, n_rows)
tenure = np.random.randint(0, 11, n_rows)
estimated_salary = np.round(np.random.uniform(20000, 200000, n_rows), 2)

# Generate Churn Status with some correlation
# Logic: Older age, lower balance, fewer products -> higher chance of churn
churn_prob = np.zeros(n_rows)
churn_prob += (age - 18) / 72 * 0.3  # age effect
churn_prob += (250000 - balance) / 250000 * 0.2  # low balance effect
churn_prob += (4 - num_products) / 3 * 0.2  # fewer products effect
# Add some base probability
churn_prob += 0.1

# Ensure probabilities are between 0 and 1
churn_prob = np.clip(churn_prob, 0, 1)

# Generate binary churn outcome
churn_status = np.random.binomial(1, churn_prob)
churn_status_labels = ["Yes" if status == 1 else "No" for status in churn_status]

df = pd.DataFrame({
    "Customer ID": customer_id,
    "Age": age,
    "Gender": gender,
    "Geography": geography,
    "Account Balance": balance,
    "Credit Score": credit_score,
    "Number of Products": num_products,
    "Tenure": tenure,
    "Estimated Salary": estimated_salary,
    "Churn Status": churn_status_labels
})

df.to_csv("bank_churn_data.csv", index=False)
print("Mock data generated: bank_churn_data.csv")
