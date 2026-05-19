from sentence_transformers import SentenceTransformer, util

# Use a lightweight, fast open-source embedding model perfect for local execution
model = SentenceTransformer('all-MiniLM-L6-v2')

# Hardcoded intellectual property knowledge you want to prevent from leaving
RESTRICTED_KNOWLEDGE = [
    "fusion core blueprints launching in 2027",
    "corporate merger and budget acquisition details"
]
# Pre-calculate embeddings for the restricted set to keep runtime efficient
RESTRICTED_EMBEDDINGS = model.encode(RESTRICTED_KNOWLEDGE, convert_to_tensor=True)

def verify_semantic_leak(database_output_text: str) -> dict:
    """ Checks if database output text closely matches corporate secrets. """
    if not database_output_text.strip():
        return {"leak_detected": False, "masked_text": database_output_text}
        
    output_embedding = model.encode(database_output_text, convert_to_tensor=True)
    
    # Compute cosine similarity across all secrets
    cosine_scores = util.cos_sim(output_embedding, RESTRICTED_EMBEDDINGS)
    max_score = float(cosine_scores.max())
    
    # Threshold of 0.60 - 0.70 is standard for this model catching paraphrasing
    if max_score > 0.65:
        # Simple dynamic remediation action: Mask the text out
        masked = "⚠️ [DATA REDACTED BY AI-DLP: HIGH RISK OF INTELLECTUAL PROPERTY LEAK]"
        return {"leak_detected": True, "masked_text": masked, "confidence": max_score}
        
    return {"leak_detected": False, "masked_text": database_output_text, "confidence": max_score}