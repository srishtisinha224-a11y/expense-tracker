import streamlit as st
import pandas as pd

st.title("💸 Smart Expense Tracker")

# Initialize session state to store expenses
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# --- BUDGET SETUP ---
st.sidebar.header("⚙️ Budget Settings")
budget = st.sidebar.number_input("Set Monthly Budget (₹)", 
                                  min_value=0.0, 
                                  step=500.0, 
                                  value=5000.0)

# --- ADD EXPENSE FORM ---
st.header("Add New Expense")

with st.form("expense_form"):
    name = st.text_input("Expense Name")
    amount = st.number_input("Amount (₹)", min_value=0.0, step=10.0)
    category = st.selectbox("Category", ["Food", "Transport", "Shopping", "Bills", "Entertainment", "Other"])
    date = st.date_input("Date")
    submitted = st.form_submit_button("Add Expense")

    if submitted:
        st.session_state.expenses.append({
            "Name": name,
            "Amount": amount,
            "Category": category,
            "Date": str(date)
        })
        st.success("Expense added!")

# --- EXPENSE HISTORY ---
st.header("📋 Expense History")

if len(st.session_state.expenses) == 0:
    st.info("No expenses added yet!")
else:
    df = pd.DataFrame(st.session_state.expenses)
    st.dataframe(df, use_container_width=True)

    # Show total at the bottom
    total = df["Amount"].sum()
    st.metric("Total Spent", f"₹{total}")

# --- CHARTS & ANALYTICS ---
st.header("📊 Analytics")

if len(st.session_state.expenses) > 0:
    df = pd.DataFrame(st.session_state.expenses)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("💰 By Category")
        category_totals = df.groupby("Category")["Amount"].sum()
        st.table(category_totals)

    with col2:
        st.subheader("📅 By Date")
        date_totals = df.groupby("Date")["Amount"].sum()
        st.table(date_totals)

else:
    st.info("Add expenses to see analytics!")

# --- BUDGET WARNING ---
st.header("⚠️ Budget Tracker")

if len(st.session_state.expenses) > 0:
    df = pd.DataFrame(st.session_state.expenses)
    total = df["Amount"].sum()
    remaining = budget - total

    st.metric("Monthly Budget", f"₹{budget}")
    st.metric("Total Spent", f"₹{total}")
    st.metric("Remaining", f"₹{remaining}")

    if total > budget:
        st.error(f"🚨 You have exceeded your budget by ₹{total - budget}!")
    elif total > budget * 0.8:
        st.warning(f"⚠️ You have used 80% of your budget!")
    else:
        st.success(f"✅ You are within your budget!")
else:
    st.info("Add expenses to track your budget!")
