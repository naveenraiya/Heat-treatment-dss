import streamlit as st

st.set_page_config(page_title="Enter Data", layout="centered")

st.title("📥 Enter Data")

# -------------------------------
# PROCESS INPUTS
# -------------------------------
st.header("Process Inputs")

steel = st.selectbox("Steel Grade", [
    "Mild Steel (0.2%C)", "EN8", "EN9", "C45", "AISI 1045",
    "EN19", "EN24", "AISI 4140", "AISI 4340",
    "EN353", "16MnCr5", "20MnCr5",
    "EN45", "SUP9",
    "D2", "H13", "O1",
    "SS 304", "SS 410",
    "EN31"
])

thickness = st.number_input("Thickness (mm)", min_value=1)
temperature = st.number_input("Furnace Temperature (°C)")
medium = st.selectbox("Quenching Medium", ["Water", "Oil", "Air"])

# -------------------------------
# LAST BATCH DATA
# -------------------------------
st.header("Last Batch Data")
st.caption("Enter data from your most recent batch")

total_parts = st.number_input("Total Parts Produced", min_value=1)
failed_parts = st.number_input("Failed Parts", min_value=0)
cost_per_part = st.number_input("Cost per Part (₹)", min_value=1)
machine_cost = st.number_input("Machine Cost per Hour (₹)", min_value=1)

# -------------------------------
# SAVE DATA
# -------------------------------
if st.button("Analyze Process"):

    st.session_state["data"] = {
        "steel": steel,
        "thickness": thickness,
        "temperature": temperature,
        "medium": medium,
        "total_parts": total_parts,
        "failed_parts": failed_parts,
        "cost_per_part": cost_per_part,
        "machine_cost": machine_cost
    }

    st.success("✅ Data saved! Go to '🔍 Process & Recommendations'")