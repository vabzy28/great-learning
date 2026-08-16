import streamlit as st
import requests
import pandas as pd

st.set_page_config(page_title="SuperKart Sales Prediction", page_icon="🛒", layout="centered")

st.title("🛒 SuperKart Sales Prediction App")
st.markdown("Enter the product and store details below to predict the total store sales revenue.")

# Input fields categorized for better UX
st.subheader("Product Details")
product_weight = st.number_input("Product Weight", min_value=0.0, max_value=50.0, value=12.5)
product_sugar_content = st.selectbox("Product Sugar Content", ["Low Sugar", "Regular", "No Sugar"])
product_allocated_area = st.number_input("Product Allocated Area (Ratio)", min_value=0.0, max_value=1.0, value=0.05)
product_type = st.selectbox("Product Type", [
    "Frozen Foods", "Dairy", "Canned", "Baking Goods", "Health and Hygiene", 
    "Fruits and Vegetables", "Snack Foods", "Household", "Meat", "Soft Drinks", 
    "Breads", "Hard Drinks", "Others", "Starchy Foods", "Breakfast", "Seafood"
])
product_mrp = st.number_input("Product MRP ($)", min_value=0.0, max_value=300.0, value=150.0)

st.subheader("Store Details")
store_id = st.selectbox("Store ID", ["OUT001", "OUT002", "OUT003", "OUT004"])
store_establishment_year = st.number_input("Store Establishment Year", min_value=1900, max_value=2026, value=1999)
store_size = st.selectbox("Store Size", ["High", "Medium", "Small"])
store_location_city_type = st.selectbox("Store Location City Type", ["Tier 1", "Tier 2", "Tier 3"])
store_type = st.selectbox("Store Type", ["Supermarket Type1", "Supermarket Type2", "Departmental Store", "Food Mart"])

# Compute Store Age dynamically consistent with preprocessing
store_age = 2010 - store_establishment_year

# Predict button
if st.button("Predict Sales Revenue", type="primary"):
    payload = {
        "Product_Weight": product_weight,
        "Product_Sugar_Content": product_sugar_content,
        "Product_Allocated_Area": product_allocated_area,
        "Product_Type": product_type,
        "Product_MRP": product_mrp,
        "Store_Id": store_id,
        "Store_Establishment_Year": int(store_establishment_year),
        "Store_Size": store_size,
        "Store_Location_City_Type": store_location_city_type,
        "Store_Type": store_type,
        "Store_Age": int(store_age)
    }
    
    try:
        backend_url = "http://backend:5000/predict"
        response = requests.post(backend_url, json=payload)
        res_data = response.json()
        
        if res_data.get('status') == 'success':
            pred_sales = res_data.get('predicted_sales_total')
            st.success(f"### Predicted Total Store Sales: ${pred_sales:,.2f}")
        else:
            st.error(f"Error from server: {res_data.get('message')}")
            
    except requests.exceptions.ConnectionError:
        st.error("Could not connect to the Flask backend service. Make sure both containers are running on the same Docker network.")
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
