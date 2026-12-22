import streamlit as st
import sqlite3
from database import save_product, get_products

st.set_page_config(page_title="Inventory System")

st.markdown("""
    <style>
    .stApp {
        background-image: url("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRr4QHhpO4xPub5L3FbhW0INoFUj6-ZoVdXlMxJQFDPtm0Jzv63K9sb8lw&s=10");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    </style>
""", unsafe_allow_html=True)
st.info("Welcome")

if "user_id" not in st.session_state:
    name = st.text_input("Enter name")
    password = st.text_input("Password", type="password")
    passwords = st.secrets["passwords"]

    if st.button("Submit"):
        if password in passwords:
            st.session_state.user_id = passwords[password]
            st.rerun()
        else:
            st.error("Wrong password")

    st.stop()

user_id = st.session_state.user_id
saved_products = get_products(user_id)


st.title("Inventory Management System")

st.sidebar.title("Main Menu")

choice = st.sidebar.radio(
    "Select Option",
    ["Add Product", "Update Stock", "Product Prices", "Stock Alert"]
)

if choice == "Add Product":
    st.header("Add Product")

    with st.form("add_product"):
        name = st.text_input("Enter Product Name")
        price = st.number_input("Enter Product Price", min_value=0)
        stock = st.number_input("Enter Stock", min_value=0, step=1)
        submit = st.form_submit_button("Add Product")

    if submit:
        name = name.strip()

        if name == "":
            st.warning("Please enter product name")
        
        elif any(row[0].lower() == name.lower() for row in saved_products):
            st.warning("Product already exists")
        
        else:
            save_product(user_id, name, price, stock)
            st.success("Product added successfully!")

elif choice == "Update Stock":
    st.header("Update Stock")

    if saved_products:
        names = [row[0] for row in saved_products]
        name = st.selectbox("Select Product", names)
        stock = st.number_input("Enter New Stock", min_value=0, step=1)

        if st.button("Update Stock"):
            conn = sqlite3.connect("stock.db")
            conn.execute(
                "UPDATE products SET stock = ? WHERE user_id = ? AND name = ?",
                (stock, user_id, name)
            )
            conn.commit()
            conn.close()
            st.success("Stock updated successfully!")
    else:
        st.warning("No products available")

elif choice == "Product Prices":
    st.header("Product Prices")

    if saved_products:
        for name, price, stock in saved_products:
            st.write(f"{name} - ₹{price}")
    else:
        st.info("No products available")

elif choice == "Stock Alert":
    st.header("Stock Alert")

    if saved_products:
        for name, price, stock in saved_products:
            if stock < 5:
                st.error(f"Low Stock Alert: {name} ({stock} left)")
            else:
                st.success(f"{name} - Stock is Normal")
    else:
        st.info("No products available")
if st.sidebar.button("Logout"):
    del st.session_state.user_id
    st.rerun()

confirm = st.sidebar.checkbox("Delete all product")

if st.sidebar.button("Reset", disabled=not confirm):
    conn = sqlite3.connect("stock.db")
    conn.execute("DELETE FROM products WHERE user_id = ?", (user_id,))
    conn.commit()
    conn.close()
    st.rerun()

st.markdown("""
    <style>
    .stApp {
        background-image: url("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcThI0d8jcDd7gmQF6OwEj6jVtBBc3z90YomacbEAVBwKw&s=10");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }
    </style>
""", unsafe_allow_html=True)




























