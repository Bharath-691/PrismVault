from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3
from ai_core.ueba_engine import check_user_anomaly
from ai_core.nlp_engine import verify_semantic_leak

app = FastAPI(title="AI-Powered DLP Gateway")

class QueryRequest(BaseModel):
    user_id: int
    hour_of_day: int
    rows_requested: int
    sql_query: str

@app.post("/gateway/execute")
def execute_database_query(request: QueryRequest):
    # --- PHASE 1: BEHAVIORAL PROFILING (UEBA) ---
    is_normal = check_user_anomaly(request.user_id, request.hour_of_day, request.rows_requested)
    if not is_normal:
        raise HTTPException(
            status_code=403, 
            detail=f"🚨 ACCESS DENIED: Anomalous database query pattern flagged by UEBA. Session isolated."
        )
        
    # --- PHASE 2: DATABASE COUPLING ---
    try:
        conn = sqlite3.connect('database/secure_vault.db')
        cursor = conn.cursor()
        cursor.execute(request.sql_query)
        rows = cursor.fetchall()
        conn.close()
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Database execution error: {str(e)}")
        
    if not rows:
        return {"status": "Success", "data": "No rows returned."}
        
    # Convert rows to string representation for our text evaluator
    raw_output_string = " ".join([str(item) for row in rows for item in row])
    
    # --- PHASE 3: SEMANTIC EVALUATION (NLP) ---
    nlp_assessment = verify_semantic_leak(raw_output_string)
    
    if nlp_assessment["leak_detected"]:
        return {
            "status": "Remediation Applied",
            "security_alert": "NLP Semantic Leak Prevented",
            "similarity_score": round(nlp_assessment["confidence"], 3),
            "data": nlp_assessment["masked_text"]
        }
        
    return {
        "status": "Success",
        "security_alert": "Clear",
        "similarity_score": round(nlp_assessment["confidence"], 3),
        "data": raw_output_string
    }