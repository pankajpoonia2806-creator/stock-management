import streamlit as st

st.set_page_config(page_title="Inventory System")

if "products" not in st.session_state:
    st.session_state.products = {}

products = st.session_state.products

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
        if name.strip() == "":
            st.warning("Please enter product name")

        elif name in products:
            st.warning("Product already exists")

        else:
            products[name] = {
                "price": price,
                "stock": stock
            }
            st.success("Product added successfully!")

elif choice == "Update Stock":

    st.header("Update Stock")

    if products:
        name = st.selectbox("Select Product", list(products.keys()))
        stock = st.number_input("Enter New Stock", min_value=0, step=1)

        if st.button("Update Stock"):
            products[name]["stock"] = stock
            st.success("Stock updated successfully!")

    else:
        st.warning("No products available")

elif choice == "Product Prices":

    st.header("Product Prices")

    if products:
        for name, data in products.items():
            st.write(f"{name} - ₹{data['price']}")
    else:
        st.info("No products available")

elif choice == "Stock Alert":

    st.header("Stock Alert")

    if products:
        for name, data in products.items():
            if data["stock"] < 5:
                st.error(f"Low Stock Alert: {name}")
            else:
                st.success(f"{name} - Stock is Normal")
    else:
        st.info("No products available")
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