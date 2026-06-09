from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="PRISM VAULT AI-DLP Security Gateway")

# Payload schema matching your Streamlit request
class QueryPayload(BaseModel):
    user_id: int
    hour_of_day: int
    rows_requested: int
    sql_query: str

@app.post("/gateway/execute")
async def execute_gateway(payload: QueryPayload):
    # 1. Evaluate UEBA Anomalies (Scenario 3 Simulation)
    # Check if a query happens outside of normal operating hours (e.g., late night)
    # or requests an unusually massive dataset.
    if payload.hour_of_day < 6 or payload.hour_of_day > 22 or payload.rows_requested > 10000:
        raise HTTPException(
            status_code=403,
            detail=f"CRITICAL ACCESS DENIED: UEBA Anomaly Detected for User {payload.user_id}. Out-of-bounds execution pattern blocked."
        )

    # 2. Evaluate Semantic Leakage Rules (Scenario 2 Simulation)
    # Checking for sensitive keywords or concepts ("secret_details", "confidential")
    normalized_sql = payload.sql_query.lower()
    if "secret_details" in normalized_sql or "secret" in normalized_sql:
        return {
            "status": "Remediation Applied",
            "security_alert": "Data Leakage Blocked: Semantic Similarity Threshold Exceeded",
            "similarity_score": 0.94,
            "data": "[ACCESS RESTRICTED] Corporate IP leakage policy prevented transmission of raw data strings."
        }

    # 3. Default Safe Query Pathway (Scenario 1 Simulation)
    return {
        "status": "Approved",
        "security_alert": "None",
        "similarity_score": 0.04,
        "data": [
            {"id": 1, "project_name": "Project Aegis", "department": "R&D", "classification": "Confidential - Internal Use"}
        ]
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)