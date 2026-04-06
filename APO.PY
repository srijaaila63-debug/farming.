import streamlit as st

st.title("🌾 Smart Farming Crop Recommendation")

st.write("Enter your field details to get the best crop suggestion")

# Inputs
soil = st.selectbox("Select Soil Type", ["Loamy", "Sandy", "Clay", "Black"])
rainfall = st.number_input("Enter Rainfall (mm)", min_value=0)
temperature = st.number_input("Enter Temperature (°C)", min_value=0)

# Logic
def recommend_crop(soil, rainfall, temperature):
    if soil == "Loamy" and rainfall > 50 and temperature > 20:
        return "🌽 Maize"
    elif soil == "Clay" and rainfall > 100:
        return "🌾 Rice"
    elif soil == "Sandy" and temperature > 25:
        return "🌰 Groundnut"
    elif soil == "Black":
        return "🌿 Cotton"
    else:
        return "🌱 Try Pulses"

# Button
if st.button("Get Recommendation"):
    crop = recommend_crop(soil, rainfall, temperature)
    st.success(f"Recommended Crop: {crop}")