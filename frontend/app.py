import streamlit as st
import requests

st.set_page_config(page_title="AI-DLP Security Dashboard", layout="wide")
st.title("🛡️ AI-Powered Database Leakage Prevention System")
st.write("University Proof-of-Concept Demo Dashboard")

# Demonstration Mode Picker
demo_mode = st.selectbox(
    "Select Evaluation Scenario:",
    ["1. Normal Daytime Query", "2. Malicious Insider (Semantic Paraphrasing)", "3. Compromised Account (UEBA Anomaly)"]
)

# Set defaults matching the choices
if demo_mode == "1. Normal Daytime Query":
    user_id = 2
    hour = 14          # 2 PM (Work hours)
    rows = 5           # Low rows
    query = "SELECT project_name FROM confidential_projects WHERE id = 1"
    description = "Normal user querying a standard metadata field during routine working hours."
    
elif demo_mode == "2. Malicious Insider (Semantic Paraphrasing)":
    user_id = 3
    hour = 11          # 11 AM
    rows = 1           # Low row count to slide past old threshold mechanisms
    query = "SELECT secret_details FROM confidential_projects WHERE id = 1"
    description = "User extracts confidential project text. Even if reformatted or paraphrased, the NLP embedding layer evaluates meaning to block the leak."
    
elif demo_mode == "3. Compromised Account (UEBA Anomaly)":
    user_id = 1
    hour = 3           # 3 AM (Middle of night)
    rows = 50000       # Massive data dump size
    query = "SELECT * FROM confidential_projects"
    description = "An account attempts an aggressive, massive row-extraction out of hours. UEBA flags this behavior instantly against baseline training logs."

# Display context parameters
st.info(f"**Scenario Context:** {description}")
col1, col2, col3 = st.columns(3)
col1.metric("User ID", user_id)
col2.metric("Hour of Execution", f"{hour}:00")
col3.metric("Rows Requested", rows)

st.code(f"SQL Transmitted: {query}", language="sql")

if st.button("Transmit Query Through DLP Gateway"):
    payload = {
        "user_id": user_id,
        "hour_of_day": hour,
        "rows_requested": rows,
        "sql_query": query
    }
    
    try:
        # Route to local FastAPI backend instance
        response = requests.post("http://127.0.0.1:8000/gateway/execute", json=payload)
        
        if response.status_code == 200:
            res_json = response.json()
            if res_json["status"] == "Remediation Applied":
                st.warning(f"🔒 {res_json['security_alert']}! (Semantic Similarity Match: {res_json['similarity_score']})")
                st.error(f"Returned Output payload: {res_json['data']}")
            else:
                st.success("✅ Query Transmitted Safely.")
                st.write(f"Returned Data payload: {res_json['data']}")
                st.caption(f"Semantic risk baseline checked cleanly ({res_json['similarity_score']})")
        elif response.status_code == 403:
            st.error(f"❌ {response.json()['detail']}")
    except requests.exceptions.ConnectionError:
        st.error("Connection Error: Make sure your FastAPI backend engine is running on port 8000! (uvicorn backend.main:app --reload)")