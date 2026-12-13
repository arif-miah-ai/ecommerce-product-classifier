
import streamlit as st
import requests
import pandas as pd
from datetime import datetime
import os


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Ecommerce AI Classifier",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. CONFIGURATION
# ==========================================

##API_URL = "http://127.0.0.1:8000"
API_URL = st.secrets.get(
    "API_URL",
    os.getenv(
        "API_URL",
        "http://127.0.0.1:8000"
    )
).rstrip("/")

CATEGORIES = [
    "Books",
    "Clothing & Accessories",
    "Electronics",
    "Household"
]


# ==========================================
# 3. SESSION STATE
# ==========================================

if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []


# ==========================================
# 4. CUSTOM CSS
# ==========================================

st.markdown(
    """
    <style>

    .main-title {
        font-size: 34px;
        font-weight: 750;
        text-align: center;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        color: gray;
        font-size: 15px;
        margin-bottom: 25px;
    }

    .result-box {
        padding: 22px;
        border-radius: 12px;
        border: 1px solid rgba(128,128,128,0.3);
        margin-top: 12px;
    }

    .category-name {
        font-size: 25px;
        font-weight: 700;
        margin-top: 5px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ==========================================
# 5. API HEALTH CHECK
# ==========================================

def check_api_health():

    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=5
        )

        return response.status_code == 200

    except requests.exceptions.RequestException:
        return False


# ==========================================
# 6. API ERROR HANDLING
# ==========================================

def get_api_error(response):

    try:
        data = response.json()
        return data.get("detail", "Prediction failed.")

    except ValueError:
        return "Server returned an invalid response."


# ==========================================
# 7. PREDICTION HISTORY
# ==========================================

def save_history(product, category):

    st.session_state.prediction_history.append({
        "Product": product,
        "Category": category,
        "Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })


# ==========================================
# 8. HEADER
# ==========================================

st.markdown(
    '<div class="main-title">'
    '🛍️ Ecommerce AI Classifier'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Intelligent Product Classification '
    'Powered by Machine Learning'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# 9. SIDEBAR
# ==========================================

with st.sidebar:

    st.title("⚙️ Dashboard")

    st.divider()

    st.subheader("Backend Status")

    api_connected = check_api_health()

    if api_connected:
        st.success("API Connected")
    else:
        st.error("API Disconnected")

    st.divider()

    st.subheader("Model Information")

    st.write("**Algorithm:** LinearSVC")
    st.write("**Features:** TF-IDF")
    st.write("**Test Accuracy:** 95.77%")
    st.write("**Categories:** 4")

    st.divider()

    st.caption(
        "Ecommerce Product Classification Project"
    )


# ==========================================
# 10. DASHBOARD METRICS
# ==========================================

history = st.session_state.prediction_history

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Predictions",
        len(history)
    )

with col2:
    st.metric(
        "Product Categories",
        len(CATEGORIES)
    )

with col3:
    st.metric(
        "Model Accuracy",
        "95.77%"
    )


st.divider()


# ==========================================
# 11. MAIN TABS
# ==========================================

single_tab, batch_tab, history_tab = st.tabs([
    "🔍 Single Prediction",
    "📦 Batch Prediction",
    "📊 Prediction History"
])


# ==========================================
# 12. SINGLE PREDICTION
# ==========================================

with single_tab:

    st.header("Single Product Classification")

    st.write(
        "Enter a product description to predict its category."
    )

    with st.form("single_prediction_form"):

        product_text = st.text_area(
            "Product Description",
            placeholder=(
                "Example: Samsung Galaxy smartphone "
                "with 128GB storage and Android operating system"
            ),
            height=130
        )

        single_submit = st.form_submit_button(
            "🚀 Predict Category",
            use_container_width=True
        )

    if single_submit:

        if not product_text.strip():

            st.warning("Please enter a product description.")

        elif len(product_text.strip()) < 3:

            st.warning(
                "Product description must contain at least 3 characters."
            )

        elif not api_connected:

            st.error(
                "Backend API is not connected. "
                "Please start FastAPI."
            )

        else:

            try:

                with st.spinner("Classifying product..."):

                    response = requests.post(
                        f"{API_URL}/predict",
                        json={"text": product_text},
                        timeout=15
                    )

                if response.status_code == 200:

                    result = response.json()

                    category = result["predicted_category"]

                    save_history(
                        product_text,
                        category
                    )

                    st.success("Prediction completed successfully!")

                    st.markdown(
                        f"""
                        <div class="result-box">
                            <div>PRODUCT DESCRIPTION</div>
                            <p>{product_text}</p>
                            <hr>
                            <div>PREDICTED CATEGORY</div>
                            <div class="category-name">
                                {category}
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                else:

                    st.error(
                        get_api_error(response)
                    )

            except requests.exceptions.RequestException as error:

                st.error(f"API connection error: {error}")


# ==========================================
# 13. BATCH PREDICTION
# ==========================================

with batch_tab:

    st.header("Batch Product Classification")

    st.write(
        "Enter multiple product descriptions. "
        "Use one line for each product."
    )

    with st.form("batch_prediction_form"):

        batch_text = st.text_area(
            "Product Descriptions",
            placeholder=(
                "Samsung Galaxy smartphone with 128GB storage\n"
                "Python programming book for beginners\n"
                "Men cotton t-shirt made of premium cotton\n"
                "Wooden dining table for home furniture"
            ),
            height=200
        )

        batch_submit = st.form_submit_button(
            "🚀 Predict All Products",
            use_container_width=True
        )

    if batch_submit:

        products = [
            line.strip()
            for line in batch_text.splitlines()
            if line.strip()
        ]

        if not products:

            st.warning(
                "Please enter at least one product description."
            )

        elif not api_connected:

            st.error(
                "Backend API is not connected."
            )

        else:

            try:

                with st.spinner(
                    f"Classifying {len(products)} products..."
                ):

                    response = requests.post(
                        f"{API_URL}/predict/batch",
                        json={"texts": products},
                        timeout=30
                    )

                if response.status_code == 200:

                    results = response.json()["predictions"]

                    table_data = []

                    for product, result in zip(products, results):

                        category = result["predicted_category"]

                        table_data.append({
                            "Product": product,
                            "Predicted Category": category,
                            "Status": "Successful"
                        })

                        save_history(product, category)

                    st.success(
                        f"Successfully classified {len(results)} products."
                    )

                    st.subheader("Prediction Results")

                    result_df = pd.DataFrame(table_data)

                    st.dataframe(
                        result_df,
                        use_container_width=True,
                        hide_index=True
                    )

                    st.download_button(
                        label="⬇️ Download Results as CSV",
                        data=result_df.to_csv(index=False).encode("utf-8"),
                        file_name="product_predictions.csv",
                        mime="text/csv"
                    )

                else:

                    st.error(
                        get_api_error(response)
                    )

            except requests.exceptions.RequestException as error:

                st.error(f"API connection error: {error}")


# ==========================================
# 14. PREDICTION HISTORY
# ==========================================

with history_tab:

    st.header("Prediction History")

    history = st.session_state.prediction_history

    if history:

        history_df = pd.DataFrame(history)

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

        csv_data = history_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "⬇️ Download Prediction History",
            data=csv_data,
            file_name="prediction_history.csv",
            mime="text/csv"
        )

        if st.button(
            "🗑️ Clear Prediction History"
        ):

            st.session_state.prediction_history = []

            st.rerun()

    else:

        st.info(
            "No prediction history available yet. "
            "Start classifying products to see your history."
        )


# ==========================================
# 15. FOOTER
# ==========================================

st.divider()

st.caption(
    "Ecommerce Product Classification | "
    "TF-IDF + LinearSVC | "
    "FastAPI Backend | "
    "Streamlit Frontend"
)
