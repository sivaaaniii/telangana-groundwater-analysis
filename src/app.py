
import streamlit as st
import joblib
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Telangana Groundwater Prediction",
    page_icon="💧",
    layout="wide"
)


# ==========================================
# 2. LOAD TRAINED MODEL
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "telangana_groundwater_model.pkl"

saved_model = joblib.load(MODEL_PATH)

model = saved_model["model"]
feature_columns = saved_model["feature_columns"]


# ==========================================
# 3. APPLICATION HEADER
# ==========================================

st.title("💧 Telangana Groundwater Level Prediction")

st.write(
    "Predict groundwater depth using historical "
    "monitoring readings and machine learning."
)


# ==========================================
# 4. SIDEBAR: MODEL INFORMATION
# ==========================================

st.sidebar.header("About the Project")

st.sidebar.write(
    "This application uses a Two-lag Linear Regression "
    "model trained on historical Telangana groundwater data."
)

st.sidebar.metric(
    "Test R²",
    f"{saved_model['test_r2']:.4f}"
)

st.sidebar.metric(
    "Test MAE",
    f"{saved_model['test_mae']:.4f} m"
)

st.sidebar.metric(
    "Test RMSE",
    f"{saved_model['test_rmse']:.4f} m"
)


# ==========================================
# 5. PREDICTION INPUT FORM
# ==========================================

st.header("Enter Groundwater Information")

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:

        district = st.text_input(
            "District",
            value="Hyderabad"
        )

        season = st.selectbox(
            "Season",
            [
                "January",
                "Pre-monsoon",
                "August",
                "Post-monsoon"
            ]
        )

        year = st.number_input(
            "Prediction Year",
            min_value=1996,
            max_value=2100,
            value=2026,
            step=1
        )

    with col2:

        latitude = st.number_input(
            "Latitude",
            value=17.3850,
            format="%.6f"
        )

        longitude = st.number_input(
            "Longitude",
            value=78.4867,
            format="%.6f"
        )

        previous_year = st.number_input(
            "Previous Year's Groundwater Level (m bgl)",
            min_value=0.0,
            max_value=200.0,
            value=5.20,
            step=0.1
        )

    two_years_ago = st.number_input(
        "Groundwater Level Two Years Ago (m bgl)",
        min_value=0.0,
        max_value=200.0,
        value=4.80,
        step=0.1
    )

    st.caption(
        "Groundwater depth is measured in metres below ground level. "
        "Higher values indicate deeper groundwater."
    )

    submitted = st.form_submit_button(
        "Predict Groundwater Level"
    )


# ==========================================
# 6. PREDICTION
# ==========================================

if submitted:

    if not district.strip():

        st.error("Please enter a district.")

    else:

        input_data = pd.DataFrame([{
            "Year": year,
            "Season": season,
            "District": district.strip(),
            "Latitude": latitude,
            "Longitude": longitude,
            "Previous_Year_WL": previous_year,
            "Two_Years_Ago_WL": two_years_ago
        }])

        input_data = input_data[feature_columns]

        prediction = model.predict(input_data)[0]

        st.divider()

        st.subheader("Prediction Result")

        st.metric(
            "Predicted Groundwater Depth",
            f"{prediction:.2f} m bgl"
        )

        if year > 2025:

            st.warning(
                "Predictions beyond 2025 are experimental and have "
                "not been validated against actual groundwater measurements."
            )

        if prediction >= 10:

            st.warning(
                "The predicted groundwater depth is relatively deep. "
                "Further local assessment is recommended."
            )

        else:

            st.info(
                "Review this prediction alongside historical readings "
                "and local groundwater conditions."
            )

        st.caption(
            "This is a model estimate, not a measured groundwater reading."
        )


# ==========================================
# 7. LOAD HISTORICAL DATA
# ==========================================

@st.cache_data
def load_historical_data():

    data_path = BASE_DIR / "data" / "Telangana_Groundwater_Master_RAW.csv"

    if not data_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {data_path}"
        )

    data = pd.read_csv(data_path)

    # Remove exact duplicate records
    data = data.drop_duplicates()

    return data


# ==========================================
# 8. HISTORICAL GROUNDWATER TRENDS
# ==========================================

st.divider()

st.header("Historical Groundwater Trends in Telangana")

try:

    historical_df = load_historical_data()

    # ======================================
    # ANNUAL AVERAGE GROUNDWATER DEPTH
    # ======================================

    annual_trend = (
        historical_df.groupby("Year", as_index=False)
        ["WL_m_bgl"]
        .mean()
    )

    st.subheader("Average Groundwater Depth by Year")

    fig, ax = plt.subplots(figsize=(10, 4))

    ax.plot(
        annual_trend["Year"],
        annual_trend["WL_m_bgl"],
        marker="o"
    )

    ax.set_xlim(1994, 2025)
    ax.set_xlabel("Year")
    ax.set_ylabel("Average groundwater depth (m bgl)")
    ax.set_title("Average Groundwater Depth by Year")
    ax.grid(True, alpha=0.3)

    st.pyplot(fig)
    plt.close(fig)

    st.caption(
        "Annual average groundwater depth calculated from available "
        "monitoring readings. Higher values indicate deeper groundwater. "
        "This is a descriptive historical trend, not a prediction."
    )

    st.write(
        "Historical records analysed:",
        len(historical_df)
    )

    # ======================================
    # DISTRICT-WISE GROUNDWATER DEPTH
    # ======================================

    st.divider()

    st.subheader("Average Groundwater Depth by District")

    district_trend = (
        historical_df.groupby("District")["WL_m_bgl"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    fig, ax = plt.subplots(figsize=(10, 9))

    ax.barh(
        district_trend["District"],
        district_trend["WL_m_bgl"]
    )

    ax.set_xlabel("Average groundwater depth (m bgl)")
    ax.set_ylabel("District")
    ax.set_title("Average Groundwater Depth by District")
    ax.invert_yaxis()
    ax.grid(axis="x", alpha=0.3)

    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    # ======================================
    # SEASONAL GROUNDWATER DEPTH
    # ======================================

    st.divider()

    st.subheader("Average Groundwater Depth by Season")

    season_trend = (
        historical_df.groupby("Season")["WL_m_bgl"]
        .mean()
        .reindex([
            "January",
            "Pre-monsoon",
            "August",
            "Post-monsoon"
        ])
        .reset_index()
    )

    st.bar_chart(
        season_trend.set_index("Season")["WL_m_bgl"],
        y_label="Average groundwater depth (m bgl)"
    )

except Exception as e:

    st.error(
        f"Unable to load historical groundwater data: {e}"
    )


# ==========================================
# END OF APPLICATION
# ==========================================
