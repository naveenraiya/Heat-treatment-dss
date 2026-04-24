import streamlit as st

st.set_page_config(page_title="Heat Treatment DSS", layout="centered")

st.title("🔥 Heat Treatment Decision Support System")

st.write("""
Welcome!

This tool helps you:
- Analyze your heat treatment process
- Identify risks and defects
- Get step-by-step recommendations
- Calculate cost savings

👉 Use the sidebar to navigate:
""")

st.markdown("""
📥 **Enter Data**  
🔍 **Process & Recommendations**  
💰 **Cost & Savings**
""")

st.info("Start by clicking on '📥 Enter Data'")