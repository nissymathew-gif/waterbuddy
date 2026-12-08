
import streamlit as st

st.set_page_config(
    page_title="WaterBuddy",
    page_icon="💧"
)

st.title("💧 Welcome to WaterBuddy!")

st.write("Your Daily Hydration Companion")

st.subheader("Let's stay hydrated!")

st.success("Your WaterBuddy app is working!")

# Water tracking button
if "water_count" not in st.session_state:
    st.session_state.water_count = 0

st.subheader("💧 Track Your Water Intake")

if st.button("🥤 Drink a Glass of Water"):
    st.session_state.water_count += 1

st.write(f"Glasses consumed: {st.session_state.water_count}")

st.write(
    f"Total water consumed: "
    f"{st.session_state.water_count * 250} ml"
)

if st.button("🔄 Reset"):
    st.session_state.water_count = 0
    st.rerun()
