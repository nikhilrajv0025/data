import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score
import pickle

def train_and_evaluate_models():
    # Load encoded data
    df = pd.read_csv("bank_churn_data_encoded.csv")
    
    # Split features and target
    X = df.drop(columns=["Churn Status"])
    y = df["Churn Status"]
    
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Initialize models
    models = {
        "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
        "Decision Tree": DecisionTreeClassifier(random_state=42),
        "Random Forest": RandomForestClassifier(random_state=42)
    }
    
    results = []
    
    # Train and evaluate
    best_model = None
    best_f1 = -1
    best_name = ""
    
    for name, model in models.items():
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred, zero_division=0)
        rec = recall_score(y_test, y_pred, zero_division=0)
        
        # Calculate F1 score
        if prec + rec > 0:
            f1 = 2 * (prec * rec) / (prec + rec)
        else:
            f1 = 0
            
        results.append({
            "Model": name,
            "Accuracy": acc,
            "Precision": prec,
            "Recall": rec,
            "F1-Score": f1
        })
        
        if f1 > best_f1:
            best_f1 = f1
            best_model = model
            best_name = name
            
    # Print results
    results_df = pd.DataFrame(results)
    print("\nModel Comparison:")
    print(results_df.to_string(index=False))
    
    print(f"\nBest Model selected: {best_name} (F1: {best_f1:.4f})")
    
    # Save the best model and features
    model_data = {
        "model": best_model,
        "features": list(X.columns)
    }
    
    with open("best_churn_model.pkl", "wb") as f:
        pickle.dump(model_data, f)
        
    print("Model successfully exported as 'best_churn_model.pkl'")

if __name__ == "__main__":
    train_and_evaluate_models()
