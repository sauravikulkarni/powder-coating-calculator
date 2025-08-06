
import streamlit as st

def calculate_cost(length_mm, width_mm, rate_per_in2=0.07):
    area_mm2 = length_mm * width_mm
    total_area_mm2 = area_mm2 * 2  # both sides
    total_area_in2 = total_area_mm2 * 0.00155  # mm² to in²
    cost_per_pc = total_area_in2 * rate_per_in2
    return total_area_mm2, total_area_in2, cost_per_pc

# App Title
st.set_page_config(page_title="Powder Coating Cost Calculator")
st.title("🔧 Powder Coating Cost Calculator")

# Inputs
st.header("Enter Sheet Dimensions and Quantity")

length = st.number_input("📏 Length (mm)", min_value=0.0, step=1.0)
width = st.number_input("📐 Width (mm)", min_value=0.0, step=1.0)
quantity = st.number_input("📦 Quantity", min_value=1, step=1)
rate = st.number_input("💰 Rate per square inch (₹)", value=0.07, step=0.01)

# Button to trigger calculation
if st.button("Calculate Cost"):
    area_mm2, area_in2, cost_per_pc = calculate_cost(length, width, rate)
    total_cost = cost_per_pc * quantity

    st.subheader("🧾 Cost Breakdown")
    st.markdown(f"- Total Area (both sides): **{area_mm2:.2f} mm²**")
    st.markdown(f"- Area per piece: **{area_in2:.2f} in²**")
    st.markdown(f"- Cost per piece: **₹{cost_per_pc:.2f}**")
    st.markdown(f"- Total cost for {quantity} pcs: **₹{total_cost:.2f}**")
