import streamlit as st
import matplotlib.pyplot as plt

st.set_page_config(page_title="Cost & Savings", layout="centered")

st.title("💰 Cost & Savings")

# -------------------------------
# LOAD DATA
# -------------------------------
if "data" not in st.session_state:
    st.warning("⚠️ Please enter data first")
    st.stop()

data = st.session_state["data"]

total = data["total_parts"]
failed = data["failed_parts"]
cost = data["cost_per_part"]
machine_cost = data["machine_cost"]
thickness = data["thickness"]

# -------------------------------
# CURRENT
# -------------------------------
current_loss = failed * cost
rejection = failed / total

# -------------------------------
# IMPROVED (UPDATED LOGIC)
# -------------------------------

# Extract needed values
temp = data["temperature"]
steel = data["steel"]
medium = data["medium"]

# Temperature ranges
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
optimal_temp = (tmin + tmax) // 2

# Temperature case
if temp == optimal_temp:
    temp_case = "best"
elif tmin <= temp <= tmax:
    temp_case = "good"
else:
    temp_case = "bad"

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

# Medium recommendation
def get_medium(group, thickness):
    if group == "low":
        return ["Water", "Oil", "Air"] if thickness < 20 else ["Oil", "Water", "Air"]
    elif group == "medium":
        return ["Oil", "Air", "Water"]
    else:
        return ["Air", "Oil", "Water"]

best, better, avoid = get_medium(group, thickness)

# -------------------------------
# NEW LOSS (GRADUAL IMPROVEMENT - NO CAP)
# -------------------------------

current_rejection = rejection

# Temperature deviation
temp_diff = abs(temp - optimal_temp)

# Smooth temperature improvement (gradual, no hard cap)
scale = 25.0
temp_improve = 0.4 * (1 - pow(2.71828, -temp_diff / scale))

# Medium improvement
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
# TIME LOSS (UNCHANGED)
# -------------------------------
holding_time = thickness / 25
time_loss = failed * holding_time
time_cost = time_loss * machine_cost

# -------------------------------
# DISPLAY
# -------------------------------
st.header("📊 Cost Analysis")

st.write(f"Current Loss: ₹{int(current_loss)}")
st.write(f"New Loss: ₹{int(new_loss)}")
st.write(f"Savings: ₹{int(current_loss - new_loss)}")

st.write(f"Time Loss: {round(time_loss,2)} hrs")
st.write(f"Time Cost: ₹{int(time_cost)}")

# -------------------------------
# GRAPH (UNCHANGED)
# -------------------------------
fig, ax = plt.subplots()
ax.bar(["Current", "Improved"], [current_loss, new_loss])
st.pyplot(fig)

st.success("✅ Optimized process reduces rejection and cost")