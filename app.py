import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.express as px
import os

# --- PAGE CONFIG ---
st.set_page_config(page_title="Bank Churn Prediction", page_icon="🏦", layout="wide")

# --- CUSTOM CSS ---
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #1f1c2c 0%, #928DAB 100%);
        color: white;
    }
    .css-1d391kg, .css-1dp5vir {
        background-color: rgba(30,30,40, 0.8) !important;
        border-radius: 10px;
        padding: 20px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
    }
    h1, h2, h3 {
        color: #ffffff !important;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 24px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: transparent;
        border-radius: 4px 4px 0px 0px;
        gap: 1px;
        padding-top: 10px;
        padding-bottom: 10px;
        color: white;
    }
    .prediction-card {
        background: rgba(255,255,255, 0.1);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.2);
        padding: 30px;
        border-radius: 20px;
        text-align: center;
        margin-top: 20px;
    }
</style>
""", unsafe_allow_html=True)

# --- LOAD MODEL ---
@st.cache_resource
def load_model():
    if os.path.exists("best_churn_model.pkl"):
        with open("best_churn_model.pkl", "rb") as f:
            data = pickle.load(f)
        return data["model"], data["features"]
    return None, None

model, feature_cols = load_model()

# --- LOAD DATA ---
@st.cache_data
def load_data():
    if os.path.exists("bank_churn_data.csv"):
        return pd.read_csv("bank_churn_data.csv")
    return None

df = load_data()

st.title("🏦 Bank Customer Churn Dashboard")
st.markdown("Analyze customer behavior and predict the likelihood of churn using our Machine Learning model.")

tab1, tab2 = st.tabs(["📊 EDA & Insights", "🔮 Churn Predictor"])

# ==========================================
# TAB 1: EDA & Insights
# ==========================================
with tab1:
    st.header("Exploratory Data Analysis")
    
    if df is not None:
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Customers", f"{len(df):,}")
        churn_rate = (df['Churn Status'] == 'Yes').mean() * 100
        col2.metric("Overall Churn Rate", f"{churn_rate:.1f}%")
        col3.metric("Avg. Account Balance", f"${df['Account Balance'].mean():,.2f}")
        
        st.divider()
        
        st.subheader("Key Visualizations")
        
        c1, c2 = st.columns(2)
        with c1:
            fig_age = px.histogram(df, x="Age", color="Churn Status", barmode="overlay", 
                                title="Age Distribution by Churn Status",
                                color_discrete_sequence=["#FF4B4B", "#00C2A8"])
            fig_age.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font_color="white")
            st.plotly_chart(fig_age, use_container_width=True)

        with c2:
            fig_bal = px.box(df, x="Churn Status", y="Account Balance", color="Churn Status",
                             title="Account Balance vs. Churn",
                             color_discrete_sequence=["#FF4B4B", "#00C2A8"])
            fig_bal.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font_color="white")
            st.plotly_chart(fig_bal, use_container_width=True)
            
        st.subheader("Product Usage")
        product_churn = df.groupby(["Number of Products", "Churn Status"]).size().reset_index(name="Count")
        fig_prod = px.bar(product_churn, x="Number of Products", y="Count", color="Churn Status", barmode="group",
                         title="Product Usage vs. Churn Status",
                         color_discrete_sequence=["#FF4B4B", "#00C2A8"])
        fig_prod.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", font_color="white")
        st.plotly_chart(fig_prod, use_container_width=True)
        
    else:
        st.warning("Data file not found. Please generate `bank_churn_data.csv` first.")

# ==========================================
# TAB 2: Churn Predictor
# ==========================================
with tab2:
    st.header("Predict Customer Churn")
    
    if model and feature_cols:
        pred_mode = st.radio("Select Prediction Mode:", ["Single Customer", "Batch Upload (CSV)"], horizontal=True)
        
        if pred_mode == "Single Customer":
            st.markdown("Enter the customer's details below to predict their probability of leaving the bank.")
            with st.form("prediction_form"):
                col1, col2, col3 = st.columns(3)
                with col1:
                    age = st.number_input("Age", min_value=18, max_value=100, value=35)
                    gender = st.selectbox("Gender", ["Male", "Female"])
                    geography = st.selectbox("Geography", ["France", "Spain", "Germany"])
                    
                with col2:
                    balance = st.number_input("Account Balance ($)", min_value=0.0, value=50000.0, format="%.2f")
                    num_products = st.number_input("Number of Products", min_value=1, max_value=4, value=1)
                    tenure = st.number_input("Tenure (years)", min_value=0, max_value=10, value=5)
                    
                with col3:
                    credit_score = st.number_input("Credit Score", min_value=300, max_value=850, value=650)
                    estimated_salary = st.number_input("Estimated Salary ($)", min_value=0.0, value=60000.0, format="%.2f")
                
                submit = st.form_submit_button("Predict Churn Risk", type="primary")
                
            if submit:
                input_df = pd.DataFrame({
                    "Age": [age],
                    "Account Balance": [balance],
                    "Credit Score": [credit_score],
                    "Number of Products": [num_products],
                    "Tenure": [tenure],
                    "Estimated Salary": [estimated_salary],
                    "Gender_Male": [1 if gender == "Male" else 0],
                    "Geography_Germany": [1 if geography == "Germany" else 0],
                    "Geography_Spain": [1 if geography == "Spain" else 0]
                })
                
                for col in feature_cols:
                    if col not in input_df.columns:
                        input_df[col] = 0
                
                input_df = input_df[feature_cols]
                
                pred = model.predict(input_df)[0]
                prob = model.predict_proba(input_df)[0][1]
                
                st.markdown("<div class='prediction-card'>", unsafe_allow_html=True)
                if pred == 1:
                    st.error(f"### 🚨 HIGH RISK: Customer is predicted to CHURN!")
                else:
                    st.success(f"### ✅ LOW RISK: Customer is predicted to STAY.")
                
                st.markdown(f"**Churn Probability: {prob:.1%}**")
                st.progress(float(prob))
                st.markdown("</div>", unsafe_allow_html=True)
                
        else:
            st.markdown("Upload a CSV file containing multiple customer records to predict churn in bulk.")
            st.info("Ensure your CSV contains columns matching the features (e.g. Age, Gender, Geography, Account Balance, Credit Score, Number of Products, Tenure, Estimated Salary).")
            
            uploaded_file = st.file_uploader("Upload CSV", type=["csv"])
            
            if uploaded_file is not None:
                try:
                    batch_df = pd.read_csv(uploaded_file)
                    st.write("Preview of Uploaded Data:")
                    st.dataframe(batch_df.head(), use_container_width=True)
                    
                    if st.button("Run Batch Prediction", type="primary"):
                        input_batch = batch_df.copy()
                        
                        # Handle potential categorical encoding directly if string cols are uploaded
                        if "Gender" in input_batch.columns:
                            input_batch["Gender_Male"] = (input_batch["Gender"] == "Male").astype(int)
                        if "Geography" in input_batch.columns:
                            input_batch["Geography_Germany"] = (input_batch["Geography"] == "Germany").astype(int)
                            input_batch["Geography_Spain"] = (input_batch["Geography"] == "Spain").astype(int)
                            
                        # Align cols with features used in model training, pad with zeros if missing
                        for col in feature_cols:
                            if col not in input_batch.columns:
                                input_batch[col] = 0
                                
                        input_batch = input_batch[feature_cols]
                        
                        predictions = model.predict(input_batch)
                        probabilities = model.predict_proba(input_batch)[:, 1]
                        
                        result_df = batch_df.copy()
                        result_df["Churn_Prediction"] = ["Yes" if p == 1 else "No" for p in predictions]
                        result_df["Churn_Probability"] = np.round(probabilities, 4)
                        
                        st.success(f"Successfully evaluated {len(result_df)} customers!")
                        st.dataframe(result_df, use_container_width=True)
                        
                        # Download button
                        csv = result_df.to_csv(index=False).encode('utf-8')
                        st.download_button(
                            label="📥 Download Predictions as CSV",
                            data=csv,
                            file_name='churn_predictions_batch.csv',
                            mime='text/csv',
                        )
                except Exception as e:
                    st.error(f"Error processing file: {e}")
            
    else:
        st.warning("Model file not found. Please train the model and generate `best_churn_model.pkl`.")
