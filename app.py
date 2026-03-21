import streamlit as st
import pandas as pd
import pickle
import datetime  # เพิ่มบรรทัดนี้

# Load model
model = pickle.load(open("rf_model.pkl", "rb"))
model_columns = pickle.load(open("model_columns.pkl", "rb"))

# Page config
st.set_page_config(
    page_title="Flight Delay Predictor",
    page_icon="✈️",
    layout="centered"
)

# Header
st.title("✈️ Flight Delay Prediction App")
st.markdown(
    "Predict whether a flight delay of **15 minutes or more** will occur."
)

st.divider()

# Layout columns (center alignment)
col1, col2 = st.columns(2)

current_year = datetime.datetime.now().year  # ดึงปีปัจจุบันอัตโนมัติ

with col1:
    year = st.selectbox(
        "📅 Select Year",
        options=list(range(2003, current_year + 1)),
        index=list(range(2003, current_year + 1)).index(current_year)  # default = ปีปัจจุบัน
    )

with col2:
    month = st.selectbox(
        "📆 Select Month",
        list(range(1, 13))
    )

arr_flights = st.number_input(
    "✈️ Number of Flights",
    min_value=1,
    value=100
)

# Carrier dropdown
carrier_list = sorted(
    [c.replace("carrier_", "")
     for c in model_columns if "carrier_" in c]
)

carrier = st.selectbox(
    "🛫 Select Carrier",
    carrier_list
)

# Airport dropdown
airport_list = sorted(
    [a.replace("airport_", "")
     for a in model_columns if "airport_" in a]
)

airport = st.selectbox(
    "🛬 Select Airport",
    airport_list
)

st.divider()

# Predict button
if st.button("🚀 Predict Flight Delay"):

    input_data = {
        "year": year,
        "month": month,
        "arr_flights": arr_flights
    }

    input_df = pd.DataFrame([input_data])

    # Add carrier column
    input_df[f"carrier_{carrier}"] = 1

    # Add airport column
    input_df[f"airport_{airport}"] = 1

    # Align columns
    input_df = input_df.reindex(
        columns=model_columns,
        fill_value=0
    )

    prediction = model.predict(input_df)[0]

    st.divider()

    if prediction == 1:
        st.error("⚠️ Delay ≥ 15 minutes expected")
    else:
        st.success("✅ No significant delay expected")

st.markdown("---")
st.caption("Developed for Airline Delay Prediction Project ✨")