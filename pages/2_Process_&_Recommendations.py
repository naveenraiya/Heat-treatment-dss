import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

st.set_page_config(page_title="Process & Recommendations", layout="centered")

st.title("🔍 Process & Recommendations")

# -------------------------------
# LOAD DATA
# -------------------------------
if "data" not in st.session_state:
    st.warning("⚠️ Please enter data first")
    st.stop()

data = st.session_state["data"]

steel = data["steel"]
thickness = data["thickness"]
temp = data["temperature"]
medium = data["medium"]

total = data["total_parts"]
failed = data["failed_parts"]
cost = data["cost_per_part"]
machine_cost = data["machine_cost"]

# -------------------------------
# MATERIAL TEMPERATURE RANGE
# -------------------------------
materials = {
    "Mild Steel (0.2%C)": (750, 800),
    "EN8": (820, 860),
    "EN9": (800, 840),
    "C45": (820, 860),
    "AISI 1045": (820, 860),

    "EN19": (830, 870),
    "EN24": (840, 880),
    "AISI 4140": (830, 870),
    "AISI 4340": (840, 880),

    "EN353": (870, 900),
    "16MnCr5": (870, 900),
    "20MnCr5": (870, 900),

    "EN45": (830, 870),
    "SUP9": (830, 870),

    "D2": (1000, 1050),
    "H13": (1000, 1050),
    "O1": (780, 820),

    "SS 304": (1000, 1100),
    "SS 410": (950, 1050),

    "EN31": (800, 850)
}

tmin, tmax = materials[steel]

# -------------------------------
# TEMPERATURE CLASSIFICATION (NEW)
# -------------------------------
optimal_temp = (tmin + tmax) // 2

if temp == optimal_temp:
    temp_case = "best"
elif tmin <= temp <= tmax:
    temp_case = "good"
else:
    temp_case = "bad"

# -------------------------------
# CALCULATIONS (UNCHANGED)
# -------------------------------
rejection = failed / total
loss = failed * cost

# Temperature status
if temp < tmin:
    temp_status = "Underheating"
elif temp > tmax:
    temp_status = "Overheating"
else:
    temp_status = "Optimal"

# Cooling severity
cooling_map = {"Water": 3, "Oil": 2, "Air": 1}
cooling = cooling_map[medium]

# Phase (kept same as before)
phase_map = {3: "Martensite", 2: "Bainite", 1: "Pearlite"}
phase = phase_map[cooling]

# Risk (same logic)
risk_score = cooling * (1 + thickness/50)

if risk_score > 4:
    risk = "High"
elif risk_score > 2:
    risk = "Medium"
else:
    risk = "Low"

# Distortion (same logic)
if cooling * thickness > 80:
    distortion = "High"
elif cooling * thickness > 40:
    distortion = "Medium"
else:
    distortion = "Low"

# Holding time
holding_time = round(thickness / 25, 2)

# -------------------------------
# DISPLAY CURRENT PROCESS
# -------------------------------
st.header("📊 Current Process")

st.write(f"Rejection Rate: {round(rejection*100,2)}%")
st.write(f"Current Loss: ₹{loss}")
st.write(f"Temperature Status: {temp_status}")
st.write(f"Phase: {phase}")
st.write(f"Crack Risk: {risk}")
st.write(f"Distortion Risk: {distortion}")
st.write(f"Recommended Holding Time: {holding_time} hours")

# -------------------------------
# GRAPH: TEMPERATURE
# -------------------------------
st.subheader("🌡️ Temperature Analysis")

fig, ax = plt.subplots()
ax.bar(["Min", "Max", "Your Temp"], [tmin, tmax, temp])
ax.set_ylabel("Temperature (°C)")
st.pyplot(fig)

# -------------------------------
# GRAPH: COOLING
# -------------------------------
st.subheader("❄️ Cooling Severity")

fig2, ax2 = plt.subplots()
ax2.bar(["Air", "Oil", "Water"], [1, 2, 3])
st.pyplot(fig2)

# -------------------------------
# RECOMMENDATIONS (UNCHANGED PART)
# -------------------------------
st.header("💡 Recommendations")

optimal_temp = (tmin + tmax) // 2

st.subheader("🔥 Heating")

if temp_case == "best":
    st.success(f"Temperature is optimal at {optimal_temp}°C")

elif temp_case == "good":
    st.warning(f"Temperature is within range, but best is {optimal_temp}°C")

else:
    st.error(f"Temperature is outside range ({tmin}-{tmax}°C)")
    st.write(f"Set temperature to {optimal_temp}°C")

# -------------------------------
# TEMPERATURE INSIGHT (NEW)
# -------------------------------
st.subheader("🧠 Temperature Insight")

if temp_case == "best":
    st.write("- Optimal temperature ensures proper phase transformation")

elif temp_case == "good":
    st.write("- Slight deviation may affect uniform material properties")

else:
    st.write("- Incorrect temperature can lead to improper structure and defects")

st.subheader("⏱️ Soaking")
st.write(f"Maintain for {holding_time} hours")

# ======================================================
# 🔥 UPDATED COOLING LOGIC (ONLY CHANGE)
# ======================================================

# Steel grouping
steel_group = {
    "Mild Steel (0.2%C)": "low", "EN8": "low", "EN9": "low", "C45": "low", "AISI 1045": "low",
    "EN19": "medium", "EN24": "medium", "AISI 4140": "medium", "AISI 4340": "medium",
    "EN45": "medium", "SUP9": "medium",
    "EN353": "high", "16MnCr5": "high", "20MnCr5": "high",
    "D2": "high", "H13": "high", "O1": "high",
    "SS 304": "high", "SS 410": "high", "EN31": "high"
}

group = steel_group[steel]

def get_medium_recommendation(group, thickness):

    if group == "low":
        if thickness < 20:
            return ["Water", "Oil", "Air"]
        else:
            return ["Oil", "Water", "Air"]

    elif group == "medium":
        if thickness > 40:
            return ["Air", "Oil", "Water"]
        else:
            return ["Oil", "Air", "Water"]

    elif group == "high":
        if thickness > 30:
            return ["Air", "Oil", "Water"]
        else:
            return ["Oil", "Air", "Water"]

# Show recommendation
st.subheader("❄️ Cooling Recommendation")

best, better, avoid = get_medium_recommendation(group, thickness)

st.write(f"✅ Best: {best}")
st.write(f"🟡 Better: {better}")
st.write(f"🔴 Avoid: {avoid}")

# Current evaluation
if medium == best:
    st.success("Current medium is optimal ✅")
elif medium == better:
    st.warning("Current medium is acceptable ⚠️")
else:
    st.error("Current medium is risky ❌")

# WHY explanation
st.subheader("🧠 Why this recommendation")

if group == "low":
    st.write("- Low hardenability steel needs faster cooling for proper hardness")

elif group == "medium":
    st.write("- Medium alloy steel requires controlled cooling to balance hardness and avoid cracks")

elif group == "high":
    st.write("- High hardenability steel forms martensite easily, so slower cooling prevents cracks")

if thickness > 30:
    st.write("- Thick sections require slower cooling to avoid internal stress")

# -------------------------------
# EXISTING WHY (KEEPED)
# -------------------------------
st.subheader("🧠 General Issues")

if temp_status == "Overheating":
    st.write("- High temperature causes grain growth")

if medium == "Water":
    st.write("- Fast cooling increases crack risk")

if thickness > 30:
    st.write("- Thick material increases distortion risk")

# -------------------------------
# -------------------------------
# NEW LOSS (GRADUAL IMPROVEMENT - NO CAP)
# -------------------------------

current_rejection = failed / total

# Temperature deviation
temp_diff = abs(temp - optimal_temp)

# Smooth temperature improvement (gradual, no hard cap)
scale = 25.0
temp_improve = 0.4 * (1 - pow(2.71828, -temp_diff / scale))

# Medium improvement (based on your best/better/avoid)
if medium == best:
    medium_improve = 0.0
elif medium == better:
    medium_improve = 0.08
else:
    medium_improve = 0.18

# Total improvement (no cap)
total_improvement = temp_improve + medium_improve

# New rejection & loss
new_rejection = current_rejection * (1 - total_improvement)
new_loss = total * new_rejection * cost

# -------------------------------
# COMPARISON TABLE
# -------------------------------
st.subheader("📊 Comparison")

options = pd.DataFrame({
    "Option": ["Current", "Optimized"],
    "Temp": [temp, optimal_temp],
    "Medium": [medium, best],
    "Risk": [risk, "Medium"],
    "Distortion": [distortion, "Medium"],
    "Loss": [loss, int(new_loss)]
})

st.dataframe(options)