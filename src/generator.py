def generate_response(query, persona, context):

    query_lower = query.lower()

    # ---------------------------
    # ERROR TYPE DETECTION
    # ---------------------------

    if "500" in query_lower or "internal server error" in query_lower:

        answer = (
            "🔧 500 Internal Server Error detected.\n\n"
            "This usually happens due to backend or server issues.\n\n"
            "Possible causes:\n"
            "- Server overload\n"
            "- Bug in backend code\n"
            "- Temporary service failure\n\n"
            "Fix steps:\n"
            "1. Check server logs\n"
            "2. Retry after some time\n"
            "3. Verify backend dependencies\n"
        )

    elif "401" in query_lower or "unauthorized" in query_lower:

        answer = (
            "🔐 401 Unauthorized error detected.\n\n"
            "This is an authentication issue.\n\n"
            "Fix steps:\n"
            "1. Check API key\n"
            "2. Verify Bearer token\n"
            "3. Ensure Authorization header is correct\n"
        )

    elif "billing" in query_lower or "refund" in query_lower:

        answer = (
            "💳 Billing issue detected.\n\n"
            "Refund policy:\n"
            "- Refund within 7 days\n"
            "- Duplicate charges checked within 48 hours\n"
            "- Refund processed in 5–7 days\n"
        )

    else:

        # fallback uses context properly
        context_text = "\n".join([c["text"] for c in context])

        answer = f"Based on retrieved knowledge:\n\n{context_text[:800]}"

    return f"Persona: {persona}\n\nAnswer:\n{answer}"