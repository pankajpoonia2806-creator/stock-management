import sqlite3
import streamlit as st

from database import save_product, get_products

LOW_STOCK = 5
A = "stock.db"

st.set_page_config(page_title="Inventory System", page_icon="📦", layout="wide")

with open("static/style.css", encoding="utf-8") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def run_query(query, params):
    conn = sqlite3.connect(A)
    try:
        conn.execute(query, params)
        conn.commit()
    finally:
        conn.close()


def delete_all_products(user_id):
    run_query("DELETE FROM products WHERE user_id = ?", (user_id,))
    st.session_state.confirm_delete = False
    st.session_state.flash = "All products deleted"
if "user_id" not in st.session_state:
    _, middle, _ = st.columns([1, 2, 1])

    with middle, st.container(key="login_box"):
        st.title("📦 Inventory System")
        
        with st.form("login"):
            name = st.text_input("Name")
            password = st.text_input("Password", type="password")
            login = st.form_submit_button("Log in", use_container_width=True)

        if login:
            passwords = st.secrets["passwords"]

            if not name.strip():
                st.warning("Please enter your name")
            elif password in passwords:
                st.session_state.user_id = passwords[password]
                st.session_state.user_name = name.strip()
                st.rerun()
            else:
                st.error("Wrong password")

    st.stop()

user_id = st.session_state.user_id
saved_products = get_products(user_id)
st.sidebar.title("Main Menu")
st.sidebar.write(f"👋 Welcome, {st.session_state.get('user_name', 'User')}")

choice = st.sidebar.radio(
    "Select Option",
    [
        "📋 Inventory",
        "📦 Add Product",
        "🔄 Update Stock",
        "💰 Product Prices",
        "⚠️ Stock Alert",
    ],
)

st.sidebar.divider()

if st.sidebar.button("Logout"):
    st.session_state.clear()
    st.rerun()

confirm = st.sidebar.checkbox("I want to delete all products", key="confirm_delete")
st.sidebar.button(
    "Delete all products",
    disabled=not confirm,
    on_click=delete_all_products,
    args=(user_id,),
)
st.title("Inventory Management System")

if choice == "📋 Inventory":
    st.header("Inventory")

    if saved_products:
        total_value = sum(price * stock for stock, price, stock in saved_products)
        low_count = sum(stock < LOW_STOCK for name, price, stock in saved_products)

        col1, col2, col3 = st.columns(3)
        col1.metric("Total products", len(saved_products))
        col2.metric("Stock value", f"₹{total_value:,.2f}")
        col3.metric("Low stock items", low_count)

        search = st.text_input("Search product").strip().lower()

        rows = [
            {
                "Product": name,
                "Price": f"₹{price:,.2f}",
                "Stock": stock,
                "Value": f"₹{price * stock:,.2f}",
                "Status": "🔴 Low stock" if stock < LOW_STOCK else "🟢 Normal",
            }
            for name, price, stock in saved_products
            if search in name.lower()
        ]

        if rows:
            st.table(rows)
        else:
            st.info("No product matches your search")
    else:
        st.info("No products yet. Add one from 📦 Add Product.")

elif choice == "📦 Add Product":
    st.header("Add Product")

    with st.form("add_product", clear_on_submit=True):
        name = st.text_input("Product name")
        price = st.number_input("Price (₹)", min_value=0.0, step=1.0, format="%.2f")
        stock = st.number_input("Stock", min_value=0, step=1)
        submit = st.form_submit_button("Add Product", type="primary")

    if submit:
        name = name.strip()

        if not name:
            st.warning("Please enter product name")
        elif any(row[0].lower() == name.lower() for row in saved_products):
            st.warning("Product already exists")
        else:
            save_product(user_id, name, price, stock)
            st.success(f"{name} added successfully!")

elif choice == "🔄 Update Stock":
    st.header("Update Stock")

    if saved_products:
        stocks = {name: stock for name, _, stock in saved_products}
        name = st.selectbox("Select product", list(stocks))

        with st.form("update_stock"):
            stock = st.number_input(
                "New stock",
                min_value=0,
                value=int(stocks[name]),
                step=1,
                key=f"stock_{name}",
            )
            submit = st.form_submit_button("Update Stock", type="primary")

        if submit:
            run_query(
                "UPDATE products SET stock = ? WHERE user_id = ? AND name = ?",
                (stock, user_id, name),
            )
            st.session_state.flash = f"{name} stock updated to {stock}"
            st.rerun()
    else:
        st.info("No products available")

elif choice == "💰 Product Prices":
    st.header("Product Prices")

    if saved_products:
        rows = [
            {"Product": name, "Price": f"₹{price:,.2f}"}
            for name, price, _ in saved_products
        ]
        st.table(rows)
    else:
        st.info("No products available")

elif choice == "⚠️ Stock Alert":
    st.header("Stock Alert")

    low = [(name, stock) for name, name, stock in saved_products if stock < LOW_STOCK]

    if not saved_products:
        st.info("No products available")
    elif not low:
        st.success("All products have enough stock")
    else:
        for name, stock in sorted(low, key=lambda item: item[1]):
            st.error(f"Low stock: {name} ({stock} left)")
