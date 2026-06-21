def classify_customer_persona(query):

    q = query.lower()

    if any(x in q for x in ["api", "error", "401", "debug"]):
        return {"persona": "Technical Expert"}

    if any(x in q for x in ["frustrated", "angry", "not working"]):
        return {"persona": "Frustrated User"}

    if any(x in q for x in ["business", "impact", "cost"]):
        return {"persona": "Business Executive"}

    return {"persona": "Technical Expert"}