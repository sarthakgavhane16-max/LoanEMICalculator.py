import streamlit as st
import math
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="Loan EMI Calculator",
    page_icon="💰",
    layout="centered"
)

st.title("💰 Loan EMI Calculator")
st.write("A simple web app to calculate EMI, total interest, and payment schedule.")

# ---------------- Sidebar Inputs ----------------
st.sidebar.header("Enter Loan Details")

loan_amount = st.sidebar.number_input("Loan Amount (₹)", min_value=1000.0, value=500000.0, step=1000.0)
annual_rate = st.sidebar.number_input("Interest Rate (% per year)", min_value=0.1, value=10.0, step=0.1)
tenure_years = st.sidebar.number_input("Loan Tenure (Years)", min_value=1, value=5)

# ---------------- EMI Calculation ----------------
monthly_rate = annual_rate / (12 * 100)
months = int(tenure_years * 12)

if monthly_rate > 0:
    emi = loan_amount * monthly_rate * ((1 + monthly_rate) ** months) / (((1 + monthly_rate) ** months) - 1)
else:
    emi = loan_amount / months

total_payment = emi * months
total_interest = total_payment - loan_amount

# ---------------- Results ----------------
st.subheader("📊 Loan Summary")

col1, col2, col3 = st.columns(3)
col1.metric("Monthly EMI", f"₹{emi:,.2f}")
col2.metric("Total Interest", f"₹{total_interest:,.2f}")
col3.metric("Total Payment", f"₹{total_payment:,.2f}")

# ---------------- Loan Breakdown Chart ----------------
st.subheader("📈 Loan Breakdown")

labels = ['Principal', 'Interest']
values = [loan_amount, total_interest]

fig, ax = plt.subplots()
ax.pie(values, labels=labels, autopct='%1.1f%%')
ax.set_title("Principal vs Interest")

st.pyplot(fig)

# ---------------- Amortization Table ----------------
st.subheader("📅 Amortization Schedule")

balance = loan_amount
schedule = []

for month in range(1, months + 1):
    interest = balance * monthly_rate
    principal = emi - interest
    balance -= principal
    balance = max(balance, 0)

    schedule.append([month, emi, principal, interest, balance])

df = pd.DataFrame(
    schedule,
    columns=["Month", "EMI (₹)", "Principal (₹)", "Interest (₹)", "Remaining Balance (₹)"]
)

st.dataframe(df)

# ---------------- Download Button ----------------
st.download_button(
    label="📥 Download Amortization Schedule (CSV)",
    data=df.to_csv(index=False),
    file_name="loan_amortization_schedule.csv",
    mime="text/csv"
)
