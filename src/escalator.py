def should_escalate(query, context, max_score):

    query_lower = query.lower()

    # ❌ No context at all → escalate
    if not context:
        return True

    # 🚨 High-risk cases → always escalate
    high_risk_keywords = ["legal", "fraud", "chargeback", "lawsuit"]
    if any(word in query_lower for word in high_risk_keywords):
        return True

    # 🧠 Billing/refund cases → DO NOT escalate if docs exist
    billing_keywords = ["billing", "refund", "payment", "charge"]
    if any(word in query_lower for word in billing_keywords):
        return False

    # 📊 Confidence-based decision (MAIN FIX)
    if max_score is None:
        return True

    if max_score < 0.35:
        return True  # low confidence → escalate

    return False


def generate_handoff(query, persona, context, scores=None):

    return {
        "persona": persona,
        "customer_issue": query,
        "retrieved_sources": list(set([c["source"] for c in context])),
        "confidence_score": max(scores) if scores else 0,
        "attempted_steps": [
            "RAG retrieval performed",
            "Context analyzed",
            "Escalation rule evaluation"
        ],
        "recommended_action": "Escalate only if unresolved or low confidence"
    }