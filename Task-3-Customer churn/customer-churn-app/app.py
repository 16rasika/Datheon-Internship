import joblib
import pandas as pd
import streamlit as st

# -- Page configuration -- #
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon = "📊",
    layout = "wide",
    initial_sidebar_state= "collapsed"
)
BASE_DIR = Path(__file__).resolve().parent
#-- Load train model--#

@st.cache_resource
def load_model():
    return joblib.load("customer_churn_logistic_regression_model.pkl")


try:
    model = load_model()
except FileNotFoundError:
    st.error(
        "Model file not found. Make sure "
        "`customer_churn_logistic_regression_model.pkl` "
        "is present in the project folder."
    )
    st.stop()
except Exception as error:
    st.error(f"Unable to load the trained model: {error}")
    st.stop()

    st.markdown(
    """
    <div class="hero-card">
        <div class="hero-badge">Machine Learning Internship Project</div>
        <h1 class="hero-title">📊 Customer Churn Predictor</h1>
        <p class="hero-subtitle">
            Enter a telecom customer's service, billing and contract information
            to estimate whether the customer is likely to discontinue the service.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
# ---------------------------------------------------------
# HERO SECTION
# ---------------------------------------------------------

st.markdown(
    """
    <div class="hero-card">
        <div class="hero-badge">Machine Learning Internship Project</div>
        <h1 class="hero-title">📊 Customer Churn Predictor</h1>
        <p class="hero-subtitle">
            Enter a telecom customer's service, billing and contract information
            to estimate whether the customer is likely to discontinue the service.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
# ---------------------------------------------------------
# INFORMATION CARDS
# ---------------------------------------------------------

info_col1, info_col2, info_col3 = st.columns(3)

with info_col1:
    st.markdown(
        """
        <div class="info-card">
            <div class="info-card-title">🎯 Project Goal</div>
            <div class="info-card-text">
                Identify customers who may leave so that a telecom company can
                take timely retention actions.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with info_col2:
    st.markdown(
        """
        <div class="info-card">
            <div class="info-card-title">🧠 Final Model</div>
            <div class="info-card-text">
                Logistic Regression was selected based on Recall, F1-score
                and ROC-AUC performance.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with info_col3:
    st.markdown(
        """
        <div class="info-card">
            <div class="info-card-title">📈 Model Output</div>
            <div class="info-card-text">
                The application displays the predicted churn class along with
                the estimated churn probability.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

st.write("")


# ---------------------------------------------------------
# CUSTOMER INPUT FORM
# ---------------------------------------------------------
st.markdown(
    """
<div class="section-heading">Customer information </div>
<div class="section-note">
Complete the section below and click Predict Customer Churn
</div>
""",
unsafe_allow_html=True
)

with st.form("customer_churn_form"):
    st.markdown(" ### 👤 Personal details")
    personal_col1,personal_col2,personal_col3,personal_col4 =st.columns(4)

    with personal_col1:
         gender = st.selectbox(
             "Gender",
             ["Female","Male"]
         )

    with personal_col2:
          senior_citizen_label = st.selectbox(
          "Senior citizen",
          ["No","Yes"]
        )
    senior_citizen = 1 if senior_citizen_label == "Yes" else 0

    with personal_col3:
        partner =st.selectbox(
           "Has a partner?",
           ["No","Yes"]
        )             
    with personal_col4:
        dependents = st.selectbox(
            "Has dependents?",
            ["No", "Yes"]
        )
    st.divider()    
    st.markdown("### 📞 Service details")
    service_col1, service_col2, service_col3 =st.columns(3)

    with service_col1:
        tenure=st.slider(
           " Tenure in months",
           min_value=0,
           max_value=72,
           value=12,
           help = "Number of months the customer has stayed with the company"
        )
        phone_service = st.selectbox(
        "Phone service",
        ["No","Yes"]
    )    

        if phone_service =="Yes":
            multiple_lines =st.selectbox(
            "Multiple lines",
            ["No","Yes"]
        )
        else:
            multiple_lines = "No phone service"
        st.info("Multiple lines automatically set to 'No phone service'.")

    with service_col2:
        internet_service=st.selectbox(
            "Interenet service",
            ["DSL","Fibre Optic", "No"]
        )        
        if internet_service == "No":
            online_security = "No interenet service"    
            online_backup = "No internet service"

            st.selectbox(
            "Online security",
            ["No internet service"],
            disabled = True
        )
            st.selectbox(
            "Online backup",
            ["No internet service"],
            disabled=True
        )
        else:
            online_security = st.selectbox(
            "Online security",
            ["No","Yes"]
        )    
        online_backup = st.selectbox(
            "Online backup",
            ["NO","Yes"]
        )
    with service_col3:
        if internet_service == "No":
            device_protection = "NO internet service"    
            tech_support =" No internet service"

            st.selectbox(
                "Device protection",
                ["No internet service"],
                disabled=True
            )

            st.selectbox(
                "Technical support",
                ["No interent service"],
                disabled =True
            )
        else:
                device_protection = st.selectbox(
                    "Device protection",
                    ["No", "Yes"]
                )

                tech_support = st.selectbox(
                    "Technical support",
                    ["No", "Yes"]
                )
    streaming_col1, streaming_col2 = st.columns(2)

    with streaming_col1:
            if internet_service == "No":
                streaming_tv = "No internet service"

                st.selectbox(
                    "Streaming TV",
                    ["No internet service"],
                    disabled=True
                )
            else:
                streaming_tv = st.selectbox(
                    "Streaming TV",
                    ["No", "Yes"]
                )
    with streaming_col2:
            if internet_service == "No":
                streaming_movies = "No internet service"

                st.selectbox(
                    "Streaming movies",
                    ["No internet service"],
                    disabled=True
                )
            else:
                streaming_movies = st.selectbox(
                    "Streaming movies",
                    ["No", "Yes"]
                )            
    st.divider()

    st.markdown("### 💳 Contract and billing")

    billing_col1, billing_col2 = st.columns(2)

    with billing_col1:
            contract = st.selectbox(
                "Contract type",
                ["Month-to-month", "One year", "Two year"]
            )

            paperless_billing = st.selectbox(
                "Paperless billing",
                ["Yes", "No"]
            )

            payment_method = st.selectbox(
                "Payment method",
                [
                    "Electronic check",
                    "Mailed check",
                    "Bank transfer (automatic)",
                    "Credit card (automatic)"
                ]
            )
    with billing_col2:
            monthly_charges = st.number_input(
                "Monthly charges",
                min_value=0.0,
                max_value=150.0,
                value=70.0,
                step=1.0
            )

            total_charges = st.number_input(
                "Total charges",
                min_value=0.0,
                value=840.0,
                step=10.0
            )

    estimated_total = monthly_charges * tenure

    st.caption(
                f"Estimated charges from tenure × monthly charges: "
                f"${estimated_total:,.2f}"
            )
    submitted = st.form_submit_button("🔍 Predict Customer Churn", use_container_width=True)
# ---------------------------------------------------------
# PREDICTION
# ---------------------------------------------------------
if submitted:

    input_data = pd.DataFrame(
        {
            "gender": [gender],
            "SeniorCitizen": [senior_citizen],
            "Partner": [partner],
            "Dependents": [dependents],
            "tenure": [tenure],
            "PhoneService": [phone_service],
            "MultipleLines": [multiple_lines],
            "InternetService": [internet_service],
            "OnlineSecurity": [online_security],
            "OnlineBackup": [online_backup],
            "DeviceProtection": [device_protection],
            "TechSupport": [tech_support],
            "StreamingTV": [streaming_tv],
            "StreamingMovies": [streaming_movies],
            "Contract": [contract],
            "PaperlessBilling": [paperless_billing],
            "PaymentMethod": [payment_method],
            "MonthlyCharges": [monthly_charges],
            "TotalCharges": [total_charges]
        }
    )
    try:
        prediction = int(model.predict(input_data)[0])
        churn_probability = float(model.predict_proba(input_data)[0][1])
    except Exception as error:
        st.error(f"Prediction failed: {error}")
        st.stop()
    
    probability_percentage = churn_probability * 100

    st.markdown("## Prediction result")

    result_col1, result_col2 = st.columns([1.7,1])

    with result_col1:
        if prediction == 1:
            st.markdown(
                f"""
                <div class="result-high">
                    <div class="result-title">
                        ⚠️ Customer is likely to churn
                    </div>
                    <p class="result-text">
                        The model identified this customer as having an elevated
                        risk of discontinuing the service. A retention offer,
                        service review or support follow-up may be useful.
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                f"""
                <div class="result-low">
                    <div class="result-title">
                        ✅ Customer is not likely to churn
                    </div>
                    <p class="result-text">
                        The model currently identifies this customer as having
                        a lower risk of leaving. Continued service quality and
                        customer engagement are still recommended.
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )
    with result_col2:
        st.metric(
            label="Estimated churn probability",
            value=f"{probability_percentage:.1f}%",
            border=True
        )

        st.progress(
            min(max(churn_probability, 0.0), 1.0)
        )

        if churn_probability >= 0.70:
            st.caption("Risk level: High")
        elif churn_probability >= 0.40:
            st.caption("Risk level: Moderate")
        else:
            st.caption("Risk level: Low")

    st.write("")

    with st.expander("View submitted customer details"):
        st.dataframe(
            input_data.T.rename(columns={0: "Customer value"}),
            use_container_width=True
            )
    st.caption(
            "This prediction is produced by a machine learning model and should "
            "support—not replace—business judgement."
        )            
        # ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.markdown(
    """
    <div class="footer">
        Developed by Rasika Kulkarni · 
    </div>
    """,
    unsafe_allow_html=True
)
