import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd
from datetime import date
import uuid

# Set page title
st.set_page_config(page_title="MCG Logistics CRM", layout="wide")

# Establish connection to Google Sheets
conn = st.connection("gsheets", type=GSheetsConnection)

# Read existing data
df = conn.read()

st.title("🚢 Mancar Global (MCG) CRM")

# Sidebar for new entries
with st.sidebar.form("new_inquiry"):
    st.subheader("New Inquiry")
    cust = st.text_input("Company Name")
    ref = st.text_input("Reference/Subject")
    mode = st.selectbox("Mode", ["Ocean", "Air"])
    qty = st.number_input("Quantity", min_value=1)
    buy = st.number_input("Buying Rate")
    sell = st.number_input("Selling Rate")
    
    if st.form_submit_button("Submit Inquiry"):
        new_data = pd.DataFrame([{
            "Inquiry ID": str(uuid.uuid4())[:8],
            "Date": str(date.today()),
            "Customer": cust,
            "Reference": ref,
            "Mode": mode,
            "Qty": qty,
            "Buying": buy,
            "Selling": sell,
            "Stage": "New Request"
        }])
        # Append and update the sheet
        updated_df = pd.concat([df, new_data], ignore_index=True)
        conn.update(data=updated_df)
        st.success("Inquiry Logged!")
        st.rerun()

# Dashboard display
st.dataframe(df, use_container_width=True)
