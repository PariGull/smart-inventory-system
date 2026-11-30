import streamlit as st
import pandas as pd

st.set_page_config(page_title="Smart Inventory System", page_icon="📦", layout="wide")

st.title("📦 Smart Inventory System")
st.write("Professional Inventory Management for Small Businesses")
st.divider()

# Initial Data
if "inventory" not in st.session_state:
    st.session_state.inventory = pd.DataFrame([
        {"Product ID": "P001", "Product Name": "Chai Patti 500g", "Category": "Grocery", "Stock": 20, "Price (Rs)": 450, "Min Stock": 5},
        {"Product ID": "P002", "Product Name": "Cheeni 1kg", "Category": "Grocery", "Stock": 3, "Price (Rs)": 180, "Min Stock": 5},
        {"Product ID": "P003", "Product Name": "Cooking Oil 1L", "Category": "Grocery", "Stock": 10, "Price (Rs)": 550, "Min Stock": 5},
        {"Product ID": "P004", "Product Name": "Biscuit Pack", "Category": "Snacks", "Stock": 2, "Price (Rs)": 80, "Min Stock": 10},
        {"Product ID": "P005", "Product Name": "Surf Excel 1kg", "Category": "Household", "Stock": 15, "Price (Rs)": 650, "Min Stock": 5},
    ])

df = st.session_state.inventory

# Dashboard
col1, col2, col3, col4 = st.columns(4)
total_value = (df['Stock'] * df['Price (Rs)']).sum()
low_stock = df[df['Stock'] <= df['Min Stock']]
out_stock = df[df['Stock'] == 0]

col1.metric("Total Products", len(df))
col2.metric("Total Stock Value", f"Rs {total_value:,}")
col3.metric("Low Stock Alert", len(low_stock))
col4.metric("Out of Stock", len(out_stock))

if len(low_stock) > 0:
    st.warning(f"⚠️ Low Stock Alert: {', '.join(low_stock['Product Name'].tolist())} - Please Reorder Soon!")

# Tabs
tab1, tab2, tab3, tab4 = st.tabs(["📋 View Inventory", "➕ Add Product", "🛒 Sell Product", "📊 Report"])

with tab1:
    st.subheader("Current Inventory")
    search = st.text_input("🔍 Search Product")
    if search:
        show_df = df[df['Product Name'].str.contains(search, case=False)]
    else:
        show_df = df
    st.dataframe(show_df, use_container_width=True, hide_index=True)

with tab2:
    st.subheader("Add New Product")
    with st.form("add_product", clear_on_submit=True):
        c1, c2 = st.columns(2)
        pid = c1.text_input("Product ID", placeholder="P006")
        pname = c2.text_input("Product Name", placeholder="e.g. Dal Chana 1kg")
        cat = c1.selectbox("Category", ["Grocery", "Snacks", "Household", "Cosmetics", "Other"])
        stock = c2.number_input("Opening Stock", 0, 10000, 10)
        price = c1.number_input("Price (Rs)", 1, 100000, 100)
        min_stock = c2.number_input("Min Stock Alert", 1, 100, 5)
        if st.form_submit_button("Add Product"):
            if pname and pid:
                new_row = pd.DataFrame([{"Product ID": pid, "Product Name": pname, "Category": cat, "Stock": stock, "Price (Rs)": price, "Min Stock": min_stock}])
                st.session_state.inventory = pd.concat([df, new_row], ignore_index=True)
                st.success(f"{pname} successfully added!")
                st.rerun()
            else:
                st.error("Please fill Product ID and Name")

with tab3:
    st.subheader("Sell Product / Billing")
    prod = st.selectbox("Select Product", df["Product Name"].tolist())
    qty = st.number_input("Quantity", 1, 100, 1)
    if st.button("Generate Bill & Update Stock"):
        idx = df[df["Product Name"] == prod].index[0]
        if df.loc[idx, "Stock"] >= qty:
            st.session_state.inventory.loc[idx, "Stock"] -= qty
            bill = qty * df.loc[idx, "Price (Rs)"]
            st.success(f"✅ Sale Successful! Total Bill: Rs {bill}")
            st.rerun()
        else:
            st.error("Not enough stock available!")

with tab4:
    st.subheader("Stock Report by Category")
    st.bar_chart(df.set_index("Product Name")["Stock"])
    st.write("Stock Value by Category")
    cat_value = df.groupby("Category").apply(lambda x: (x["Stock"] * x["Price (Rs)"]).sum())
    st.bar_chart(cat_value)

st.divider()
st.caption("Smart Inventory System | Developed by Pari Gull | For Educational Purpose")
